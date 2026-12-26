from fastapi import APIRouter, FastAPI
from lagom import Container

from ..ports import Router
from .schema import ChannelDTO, DraftDTO, ModeDTO
from .views import ChannelViews, DraftViews


class ChannelRouter(Router):
    def __init__(self, app: FastAPI) -> None:
        self._app = app
        self._router = APIRouter(prefix="/api/channels", tags=["channels"])

    def channel_router(self, channels: ChannelViews) -> None:
        router = self._router
        router.get("/modes", response_model=list[ModeDTO])(channels.list_modes)
        router.get("", response_model=list[ChannelDTO])(channels.list_channels)
        router.post("", status_code=201, response_model=ChannelDTO)(channels.create_channel)
        router.put("/{channel_id}", response_model=ChannelDTO)(channels.edit_channel)

    def drafts_router(self, drafts: DraftViews) -> None:
        router = self._router
        path = "/{channel_id}/drafts"
        router.get(path, response_model=list[DraftDTO])(drafts.list_drafts)
        router.post(path, status_code=201, response_model=DraftDTO)(drafts.create_draft)
        router.put(path + "/{draft_id}", response_model=DraftDTO)(drafts.edit_draft)

    def setup(self, container: Container) -> None:
        self.channel_router(container[ChannelViews])
        self.drafts_router(container[DraftViews])
        self._app.include_router(self._router)
