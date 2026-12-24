from fastapi import APIRouter, HTTPException, Path, Request
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute

from app import database, schemas, service, triage

router = APIRouter(
    responses={
        422: {"model": schemas.ErrorResponse},
        500: {"model": schemas.ErrorResponse},
    }
)


def reject_query(request: Request, *, redact=False):
    if request.query_params:
        raise HTTPException(
            422,
            detail=[
                {
                    "type": "extra_forbidden",
                    "loc": ["query"] if redact else ["query", next(iter(request.query_params))],
                    "msg": "Зайвий параметр запиту.",
                }
            ],
        )


@router.get("/health", response_model=schemas.HealthResponse)
def health(request: Request):
    reject_query(request)
    return {"status": "ok"}


@router.get("/users", response_model=list[schemas.UserResponse])
def users(request: Request):
    reject_query(request)
    return database.list_users(request.app.state.db_path)


MESSAGES = {
    "invalid_filter": "Недопустиме значення фільтра.",
    "invalid_author": "Ідентифікатор автора має дорівнювати 1 або 2.",
    "empty_patch": "Передайте хоча б одне поле для редагування.",
    "invalid_assignee": "Виконавець має належати до довідника.",
    "invalid_status": "Невідомий статус заявки.",
    "missing": "Відсутнє обов’язкове поле або тіло запиту.",
    "json_invalid": "Некоректний JSON.",
    "invalid_type": "Неприпустимий тип даних.",
    "null_not_allowed": "Значення null заборонене.",
    "string_too_short": "Назва після очищення повинна містити щонайменше 3 символи.",
    "string_too_long": "Перевищено допустиму довжину тексту.",
    "invalid_priority": "Допустимі пріоритети: low, medium, high.",
    "invalid_issue_id": "Ідентифікатор має бути додатним цілим числом.",
    "extra_forbidden": "Зайве поле запиту.",
}


def validation_detail(error):
    loc = error["loc"]
    code = error["type"]
    if loc[0] == "query":
        code = "invalid_filter"
    elif loc[0] == "path":
        code = "invalid_issue_id"
    elif code == "extra_forbidden":
        loc = loc[:1]  # Unknown keys are arbitrary client input.
    elif code == "value_error" and error.get("input") == {}:
        code = "empty_patch"
    elif code not in ("missing", "json_invalid"):
        if error.get("input") is None:
            code = "null_not_allowed"
        elif code == "literal_error" and isinstance(error.get("input"), str):
            code = "invalid_status" if loc[-1] == "status" else "invalid_priority"
        elif loc[-1] == "author_id" and code in ("greater_than_equal", "less_than_equal"):
            code = "invalid_author"
        elif loc[-1] == "assignee_id" and code in ("greater_than_equal", "less_than_equal"):
            code = "invalid_assignee"
        elif code not in MESSAGES:
            code = "invalid_type"
    message = MESSAGES[code]
    if loc[-1] == "text" and code in ("string_too_short", "string_too_long"):
        message = "Після очищення коментар має містити від 1 до 1000 символів."
    return {"type": code, "loc": list(loc), "msg": message}


class IssueRoute(APIRoute):
    def get_route_handler(self):
        handle = super().get_route_handler()

        async def checked(request: Request):
            if self.endpoint is list_issues:
                for key in request.query_params:
                    if key not in ("status", "priority"):
                        reject_query(request, redact=True)
                    if len(request.query_params.getlist(key)) > 1:
                        raise HTTPException(422, detail=[{
                            "type": "invalid_filter", "loc": ["query", key],
                            "msg": "Фільтр можна вказати лише один раз.",
                        }])
            else:
                reject_query(request, redact=True)
            raw_id = request.path_params.get("id")
            if raw_id is not None and not (raw_id.isascii() and raw_id.isdecimal()):
                raise HTTPException(422, detail=[{
                    "type": "invalid_issue_id", "loc": ["path", "id"],
                    "msg": MESSAGES["invalid_issue_id"],
                }])
            if self.endpoint is triage_issue and await request.body():
                raise HTTPException(422, detail=[{
                    "type": "extra_forbidden", "loc": ["body"],
                    "msg": "Запит рекомендації не приймає тіла.",
                }])
            if request.method in ("POST", "PATCH"):
                media = request.headers.get("content-type", "").split(";")[0]
                if media.strip().lower() != "application/json" and await request.body():
                    raise HTTPException(415, detail=[{
                        "type": "unsupported_media_type", "loc": ["body"],
                        "msg": "Очікується application/json.",
                    }])
            try:
                return await handle(request)
            except RequestValidationError as exc:
                raise HTTPException(422, detail=[
                    validation_detail(e) for e in exc.errors()
                ]) from exc

        return checked


issues = APIRouter(route_class=IssueRoute)


@issues.post("/issues", status_code=201, response_model=schemas.IssueResponse,
             responses={415: {"model": schemas.ErrorResponse}})
def create_issue(request: Request, data: schemas.IssueCreate):
    return service.create_issue(request.app.state.db_path, data)


@issues.get("/issues", response_model=list[schemas.IssueResponse])
def list_issues(
    request: Request,
    status: schemas.Status | None = None,
    priority: schemas.Priority | None = None,
):
    return service.list_issues(request.app.state.db_path, status, priority)


@issues.get("/issues/{id}", response_model=schemas.IssueResponse,
            responses={404: {"model": schemas.ErrorResponse}})
def get_issue(request: Request, id: int = Path(gt=0)):
    issue = service.get_issue(request.app.state.db_path, id)
    return require_issue(issue)


def require_issue(issue):
    if issue is None:
        raise HTTPException(404, detail=[{
            "type": "issue_not_found", "loc": ["path", "id"], "msg": "Заявку не знайдено.",
        }])
    return issue


PATCH_ERRORS = {code: {"model": schemas.ErrorResponse} for code in (404, 409, 415)}


@issues.patch("/issues/{id}", response_model=schemas.IssueResponse, responses=PATCH_ERRORS)
def patch_issue(request: Request, data: schemas.IssuePatch, id: int = Path(gt=0)):
    try:
        return require_issue(service.update_issue(request.app.state.db_path, id, data))
    except service.IssueClosed as exc:
        raise HTTPException(409, detail=[{
            "type": "issue_closed", "loc": ["body"],
            "msg": "Закриту заявку не можна редагувати.",
        }]) from exc


@issues.patch("/issues/{id}/status", response_model=schemas.IssueResponse, responses=PATCH_ERRORS)
def patch_status(request: Request, data: schemas.IssueStatusUpdate, id: int = Path(gt=0)):
    try:
        return require_issue(service.update_issue(request.app.state.db_path, id, data))
    except service.InvalidTransition as exc:
        raise HTTPException(409, detail=[{
            "type": "invalid_status_transition", "loc": ["body", "status"],
            "msg": "Такий перехід між статусами заборонено.",
        }]) from exc


@issues.post(
    "/issues/{id}/comments",
    status_code=201,
    response_model=schemas.CommentResponse,
    responses={code: {"model": schemas.ErrorResponse} for code in (404, 415)},
)
def create_comment(request: Request, data: schemas.CommentCreate, id: int = Path(gt=0)):
    try:
        return require_issue(service.create_comment(request.app.state.db_path, id, data))
    except service.InvalidAuthor as exc:
        raise HTTPException(422, detail=[{
            "type": "invalid_author", "loc": ["body", "author_id"],
            "msg": MESSAGES["invalid_author"],
        }]) from exc


@issues.get(
    "/issues/{id}/comments",
    response_model=list[schemas.CommentResponse],
    responses={404: {"model": schemas.ErrorResponse}},
)
def list_comments(request: Request, id: int = Path(gt=0)):
    return require_issue(service.list_comments(request.app.state.db_path, id))


@issues.post(
    "/issues/{id}/triage",
    response_model=triage.TriageResponse,
    responses={404: {"model": schemas.ErrorResponse}},
)
def triage_issue(request: Request, id: int = Path(gt=0)):
    state = request.app.state
    provider = getattr(state, "triage_provider", None)
    algorithm = getattr(state, "triage_algorithm", "baseline")
    factory = {"baseline": triage.TriageRun, "agent": triage.AgentRun}[algorithm]
    run = factory(provider)
    request.state.triage_run = run
    return require_issue(service.recommend_issue(state.db_path, id, run))


router.include_router(issues)
