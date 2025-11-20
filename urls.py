class BaseUrls:
    BASE_URL = "https://stellarburgers.education-services.ru"


class UserUrls:
    CREATE_USER = f"{BaseUrls.BASE_URL}/api/auth/register"
    LOGIN_USER = f"{BaseUrls.BASE_URL}/api/auth/login"
    DATA_USER = f"{BaseUrls.BASE_URL}/api/auth/user"




class OrderUrls:
    USER_ORDERS = f"{BaseUrls.BASE_URL}/api/orders"
    CREATE_ORDER = f"{BaseUrls.BASE_URL}/api/orders"
    DATA_INGREDIENTS = f"{BaseUrls.BASE_URL}/api/ingredients"
