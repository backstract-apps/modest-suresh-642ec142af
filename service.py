from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def get_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    parent_id: int = raw_data.parent_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "parent_id": parent_id,
        "created_at": created_at,
        "description": description,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def get_post_tags(db: Session):

    query = db.query(models.PostTags)

    post_tags_all = query.all()
    post_tags_all = (
        [new_data.to_dict() for new_data in post_tags_all]
        if post_tags_all
        else post_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_tags_all": post_tags_all},
    }
    return res


async def get_tags(db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def get_post_categories(db: Session):

    query = db.query(models.PostCategories)

    post_categories_all = query.all()
    post_categories_all = (
        [new_data.to_dict() for new_data in post_categories_all]
        if post_categories_all
        else post_categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_all": post_categories_all},
    }
    return res


async def get_post_categories_post_id(db: Session, post_id: int):

    query = db.query(models.PostCategories)
    query = query.filter(and_(models.PostCategories.post_id == post_id))

    post_categories_one = query.first()

    post_categories_one = (
        (
            post_categories_one.to_dict()
            if hasattr(post_categories_one, "to_dict")
            else vars(post_categories_one)
        )
        if post_categories_one
        else post_categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_one": post_categories_one},
    }
    return res


async def get_posts_id(db: Session, id: int):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    posts_one = query.first()

    posts_one = (
        (posts_one.to_dict() if hasattr(posts_one, "to_dict") else vars(posts_one))
        if posts_one
        else posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_one": posts_one},
    }
    return res


async def delete_post_tags_post_id(db: Session, post_id: int):

    query = db.query(models.PostTags)
    query = query.filter(and_(models.PostTags.post_id == post_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        post_tags_deleted = record_to_delete.to_dict()
    else:
        post_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_tags_deleted": post_tags_deleted},
    }
    return res


async def put_post_categories_post_id(
    db: Session, raw_data: schemas.PutPostCategoriesPostId
):
    post_id: int = raw_data.post_id
    category_id: int = raw_data.category_id

    query = db.query(models.PostCategories)
    query = query.filter(and_(models.PostCategories.post_id == post_id))
    post_categories_edited_record = query.first()

    if post_categories_edited_record:
        for key, value in {"post_id": post_id, "category_id": category_id}.items():
            setattr(post_categories_edited_record, key, value)

        db.commit()
        db.refresh(post_categories_edited_record)

        post_categories_edited_record = (
            post_categories_edited_record.to_dict()
            if hasattr(post_categories_edited_record, "to_dict")
            else vars(post_categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_edited_record": post_categories_edited_record},
    }
    return res


async def delete_post_categories_post_id(db: Session, post_id: int):

    query = db.query(models.PostCategories)
    query = query.filter(and_(models.PostCategories.post_id == post_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        post_categories_deleted = record_to_delete.to_dict()
    else:
        post_categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_deleted": post_categories_deleted},
    }
    return res


async def post_post_categories(db: Session, raw_data: schemas.PostPostCategories):
    post_id: int = raw_data.post_id
    category_id: int = raw_data.category_id

    record_to_be_added = {"post_id": post_id, "category_id": category_id}
    new_post_categories = models.PostCategories(**record_to_be_added)
    db.add(new_post_categories)
    db.commit()
    db.refresh(new_post_categories)
    post_categories_inserted_record = new_post_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_inserted_record": post_categories_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    display_name: str = raw_data.display_name
    bio: str = raw_data.bio
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "role": role,
            "email": email,
            "username": username,
            "created_at": created_at,
            "display_name": display_name,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_post_tags_post_id(db: Session, post_id: int):

    query = db.query(models.PostTags)
    query = query.filter(and_(models.PostTags.post_id == post_id))

    post_tags_one = query.first()

    post_tags_one = (
        (
            post_tags_one.to_dict()
            if hasattr(post_tags_one, "to_dict")
            else vars(post_tags_one)
        )
        if post_tags_one
        else post_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_tags_one": post_tags_one},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    post_id: int = raw_data.post_id
    user_id: int = raw_data.user_id
    parent_comment_id: int = raw_data.parent_comment_id
    content: str = raw_data.content
    status: str = raw_data.status
    author_name: str = raw_data.author_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "content": content,
        "post_id": post_id,
        "user_id": user_id,
        "created_at": created_at,
        "author_name": author_name,
        "parent_comment_id": parent_comment_id,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    post_id: int = raw_data.post_id
    user_id: int = raw_data.user_id
    parent_comment_id: int = raw_data.parent_comment_id
    content: str = raw_data.content
    status: str = raw_data.status
    author_name: str = raw_data.author_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "content": content,
            "post_id": post_id,
            "user_id": user_id,
            "created_at": created_at,
            "author_name": author_name,
            "parent_comment_id": parent_comment_id,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res


async def post_posts(db: Session, raw_data: schemas.PostPosts):
    author_id: int = raw_data.author_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    content_raw: str = raw_data.content_raw
    status: str = raw_data.status
    published_at: str = convert_to_datetime(raw_data.published_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "slug": slug,
        "title": title,
        "status": status,
        "author_id": author_id,
        "created_at": created_at,
        "content_raw": content_raw,
        "published_at": published_at,
    }
    new_posts = models.Posts(**record_to_be_added)
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    posts_inserted_record = new_posts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_inserted_record": posts_inserted_record},
    }
    return res


async def put_posts_id(db: Session, raw_data: schemas.PutPostsId):
    id: int = raw_data.id
    author_id: int = raw_data.author_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    content_raw: str = raw_data.content_raw
    status: str = raw_data.status
    published_at: str = convert_to_datetime(raw_data.published_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))
    posts_edited_record = query.first()

    if posts_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "title": title,
            "status": status,
            "author_id": author_id,
            "created_at": created_at,
            "content_raw": content_raw,
            "published_at": published_at,
        }.items():
            setattr(posts_edited_record, key, value)

        db.commit()
        db.refresh(posts_edited_record)

        posts_edited_record = (
            posts_edited_record.to_dict()
            if hasattr(posts_edited_record, "to_dict")
            else vars(posts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_edited_record": posts_edited_record},
    }
    return res


async def delete_posts_id(db: Session, id: int):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        posts_deleted = record_to_delete.to_dict()
    else:
        posts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_deleted": posts_deleted},
    }
    return res


async def post_tags(db: Session, raw_data: schemas.PostTags):
    name: str = raw_data.name
    slug: str = raw_data.slug
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"name": name, "slug": slug, "created_at": created_at}
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
    }
    return res


async def delete_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res


async def put_post_tags_post_id(db: Session, raw_data: schemas.PutPostTagsPostId):
    post_id: int = raw_data.post_id
    tag_id: int = raw_data.tag_id

    query = db.query(models.PostTags)
    query = query.filter(and_(models.PostTags.post_id == post_id))
    post_tags_edited_record = query.first()

    if post_tags_edited_record:
        for key, value in {"tag_id": tag_id, "post_id": post_id}.items():
            setattr(post_tags_edited_record, key, value)

        db.commit()
        db.refresh(post_tags_edited_record)

        post_tags_edited_record = (
            post_tags_edited_record.to_dict()
            if hasattr(post_tags_edited_record, "to_dict")
            else vars(post_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_tags_edited_record": post_tags_edited_record},
    }
    return res


async def put_tags_id(db: Session, raw_data: schemas.PutTagsId):
    id: int = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "created_at": created_at,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()
        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def put_categories_id(db: Session, raw_data: schemas.PutCategoriesId):
    id: int = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    parent_id: int = raw_data.parent_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "parent_id": parent_id,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()
        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_posts(db: Session):

    query = db.query(models.Posts)

    posts_all = query.all()
    posts_all = (
        [new_data.to_dict() for new_data in posts_all] if posts_all else posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_all": posts_all},
    }
    return res


async def post_post_tags(db: Session, raw_data: schemas.PostPostTags):
    post_id: int = raw_data.post_id
    tag_id: int = raw_data.tag_id

    record_to_be_added = {"tag_id": tag_id, "post_id": post_id}
    new_post_tags = models.PostTags(**record_to_be_added)
    db.add(new_post_tags)
    db.commit()
    db.refresh(new_post_tags)
    post_tags_inserted_record = new_post_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_tags_inserted_record": post_tags_inserted_record},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    display_name: str = raw_data.display_name
    bio: str = raw_data.bio
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "bio": bio,
        "role": role,
        "email": email,
        "username": username,
        "created_at": created_at,
        "display_name": display_name,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res
