from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    display_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    display_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Posts(BaseModel):
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content_raw: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadPosts(BaseModel):
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content_raw: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    author_name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadComments(BaseModel):
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    author_name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    parent_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    parent_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PostCategories(BaseModel):
    post_id: int
    category_id: int


class ReadPostCategories(BaseModel):
    post_id: int
    category_id: int
    class Config:
        from_attributes = True


class PostTags(BaseModel):
    post_id: int
    tag_id: int


class ReadPostTags(BaseModel):
    post_id: int
    tag_id: int
    class Config:
        from_attributes = True




class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    parent_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostCategoriesPostId(BaseModel):
    post_id: int = Field(...)
    category_id: int = Field(...)

    class Config:
        from_attributes = True



class PostPostCategories(BaseModel):
    post_id: int = Field(...)
    category_id: int = Field(...)

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    display_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    author_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    parent_comment_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    author_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPosts(BaseModel):
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content_raw: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostsId(BaseModel):
    id: int = Field(...)
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content_raw: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostTagsPostId(BaseModel):
    post_id: int = Field(...)
    tag_id: int = Field(...)

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    parent_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPostTags(BaseModel):
    post_id: int = Field(...)
    tag_id: int = Field(...)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    display_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPostCategoriesPostIdQueryParams(BaseModel):
    """Query parameter validation for get_post_categories_post_id"""
    post_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetPostsIdQueryParams(BaseModel):
    """Query parameter validation for get_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostTagsPostIdQueryParams(BaseModel):
    """Query parameter validation for delete_post_tags_post_id"""
    post_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeletePostCategoriesPostIdQueryParams(BaseModel):
    """Query parameter validation for delete_post_categories_post_id"""
    post_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPostTagsPostIdQueryParams(BaseModel):
    """Query parameter validation for get_post_tags_post_id"""
    post_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
