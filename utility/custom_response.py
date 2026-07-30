
from fastapi.responses import JSONResponse


class CustomResponse(JSONResponse):
    def render(self, content):
        enveloped_content = {
            "success": True,
            "version": "v1.2",
            "server_id": "prod-node-01",
            "data": content
        }

        return super().render(enveloped_content)
