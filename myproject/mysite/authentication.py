import requests
from django.conf import settings
from rest_framework import authentication, exceptions


class AuthUser:
    """Объект пользователя для Django на основе данных из FastAPI"""

    def __init__(self, user_data):
        self.id = user_data.get("id")
        self.username = user_data.get("username")
        self.email = user_data.get("email")
        # Получаем статус из FastAPI (убедись, что схема UserAuthThreeObj его отдает)
        self.status = user_data.get("status")
        self.is_authenticated = True

    def __str__(self):
        return self.username


class AuthServiceAuthentication(authentication.BaseAuthentication):
    """Валидация токена через FastAPI Auth-сервис"""

    def authenticate(self, request):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return None

        token = auth_header.split(" ")[1]

        # МЕНЯЕМ URL НА /auth/verify/
        auth_url = f"{getattr(settings, 'AUTH_SERVICE_URL', 'http://127.0.0.1:8001')}/auth/verify/"
        headers = {"Authorization": f"Bearer {token}"}

        try:
            response = requests.get(auth_url, headers=headers, timeout=5)
            if response.status_code != 200:
                raise exceptions.AuthenticationFailed(
                    "Невалидный или просроченный токен"
                )

            user_data = response.json()
            user = AuthUser(user_data)
            return (user, token)

        except requests.RequestException:
            raise exceptions.AuthenticationFailed(
                "Сервис аутентификации недоступен"
            )