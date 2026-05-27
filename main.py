from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from repositories import (
    UsersRepository,
    FlowersRepository,
    PurchasesRepository
)

app = FastAPI()

templates = Jinja2Templates(directory="templates")

users_repository = UsersRepository()
flowers_repository = FlowersRepository()
purchases_repository = PurchasesRepository()


@app.get("/signup", response_class=HTMLResponse)
def signup_page(request: Request):
    return templates.TemplateResponse(
        "signup.html",
        {
            "request": request
        }
    )


@app.post("/signup")
async def signup(
    email: str = Form(),
    full_name: str = Form(),
    password: str = Form(),
    photo: UploadFile = File()
):
    photo_name = photo.filename

    users_repository.add_user(
        email=email,
        full_name=full_name,
        password=password,
        photo=photo_name
    )

    return RedirectResponse(
        "/login",
        status_code=302
    )


@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {
            "request": request
        }
    )


@app.post("/login")
def login(
    email: str = Form(),
    password: str = Form()
):
    user = users_repository.get_by_email(email)

    if not user:
        return HTMLResponse(
            content="User not found",
            status_code=404
        )

    if user.password != password:
        return HTMLResponse(
            content="Wrong password",
            status_code=400
        )

    response = RedirectResponse(
        "/profile",
        status_code=302
    )

    response.set_cookie(
        key="user_id",
        value=user.id
    )

    return response


@app.get("/profile", response_class=HTMLResponse)
def profile(
    request: Request
):
    user_id = request.cookies.get("user_id")

    if not user_id:
        return HTMLResponse(
            content="Unauthorized",
            status_code=401
        )

    user = users_repository.get_by_id(
        int(user_id)
    )

    return templates.TemplateResponse(
        "profile.html",
        {
            "request": request,
            "user": user
        }
    )


@app.get("/flowers", response_class=HTMLResponse)
def flowers_page(request: Request):
    flowers = flowers_repository.get_all()

    return templates.TemplateResponse(
        "flowers.html",
        {
            "request": request,
            "flowers": flowers
        }
    )


@app.post("/flowers")
def create_flower(
    title: str = Form(),
    count: int = Form(),
    price: int = Form()
):
    flowers_repository.add_flower(
        title=title,
        count=count,
        price=price
    )

    return RedirectResponse(
        "/flowers",
        status_code=302
    )


@app.post("/cart/items")
def add_to_cart(
    request: Request,
    flower_id: int = Form()
):
    cart = request.cookies.get(
        "cart",
        ""
    )

    if cart == "":
        cart_items = []
    else:
        cart_items = cart.split(",")

    cart_items.append(str(flower_id))

    response = RedirectResponse(
        "/flowers",
        status_code=302
    )

    response.set_cookie(
        key="cart",
        value=",".join(cart_items)
    )

    return response


@app.get("/cart/items", response_class=HTMLResponse)
def cart_page(request: Request):
    cart = request.cookies.get(
        "cart",
        ""
    )

    flowers = []
    total = 0

    if cart != "":
        ids = cart.split(",")

        for flower_id in ids:
            flower = flowers_repository.get_by_id(
                int(flower_id)
            )

            if flower:
                flowers.append(flower)
                total += flower.price

    return templates.TemplateResponse(
        "cart.html",
        {
            "request": request,
            "flowers": flowers,
            "total": total
        }
    )


@app.post("/purchased")
def purchased(
    request: Request
):
    user_id = request.cookies.get("user_id")

    if not user_id:
        return HTMLResponse(
            content="Unauthorized",
            status_code=401
        )

    cart = request.cookies.get(
        "cart",
        ""
    )

    if cart != "":
        ids = cart.split(",")

        for flower_id in ids:
            purchases_repository.add_purchase(
                user_id=int(user_id),
                flower_id=int(flower_id)
            )

    response = RedirectResponse(
        "/purchased",
        status_code=302
    )

    response.delete_cookie("cart")

    return response


@app.get("/purchased", response_class=HTMLResponse)
def purchased_page(
    request: Request
):
    user_id = request.cookies.get("user_id")

    if not user_id:
        return HTMLResponse(
            content="Unauthorized",
            status_code=401
        )

    purchases = purchases_repository.get_by_user_id(
        int(user_id)
    )

    flowers = []

    for purchase in purchases:
        flower = flowers_repository.get_by_id(
            purchase.flower_id
        )

        if flower:
            flowers.append(flower)

    return templates.TemplateResponse(
        "purchased.html",
        {
            "request": request,
            "flowers": flowers
        }
    )