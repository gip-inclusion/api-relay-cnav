from django.urls import path

from api_relay_cnav.api.views import IdentityView, OpenAPISchemaView


app_name = "api"

urlpatterns = [
    path("", OpenAPISchemaView.as_view(), name="openapi_schema"),
    path("identity/", IdentityView.as_view(), name="identity"),
]
