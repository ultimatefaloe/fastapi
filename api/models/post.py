from pydantic import BaseModel


class UserPostIn(BaseModel):
    body: str


class UserPost(UserPostIn):
    id: int


class UserCommentIn(BaseModel):
    body: str
    post_id: int


class Comment(UserCommentIn):
    id: int


class UserPostWithComment(BaseModel):
    post: UserPost
    comment: list[Comment]
