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
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def post_integrations(
    request: Request,
    db: Session,
    raw_data: schemas.PostIntegrations,
):
    user_id: Union[int, float] = raw_data.user_id
    provider_name: str = raw_data.provider_name
    access_token: str = raw_data.access_token
    refresh_token: str = raw_data.refresh_token
    sync_enabled: Union[int, float] = raw_data.sync_enabled
    last_synced_at: str = convert_to_datetime(raw_data.last_synced_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "created_at": created_at,
        "access_token": access_token,
        "sync_enabled": sync_enabled,
        "provider_name": provider_name,
        "refresh_token": refresh_token,
        "last_synced_at": last_synced_at,
    }
    new_integrations = models.Integrations(**record_to_be_added)
    db.add(new_integrations)
    db.commit()
    db.refresh(new_integrations)
    integrations_inserted_record = new_integrations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integrations_inserted_record": integrations_inserted_record},
    }
    return res


async def post_reminders(
    request: Request,
    db: Session,
    raw_data: schemas.PostReminders,
):
    task_id: Union[int, float] = raw_data.task_id
    reminder_type: str = raw_data.reminder_type
    trigger_time: str = convert_to_datetime(raw_data.trigger_time)
    recurrence_rule: str = raw_data.recurrence_rule
    location_data: str = raw_data.location_data
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "task_id": task_id,
        "is_active": is_active,
        "created_at": created_at,
        "trigger_time": trigger_time,
        "location_data": location_data,
        "reminder_type": reminder_type,
        "recurrence_rule": recurrence_rule,
    }
    new_reminders = models.Reminders(**record_to_be_added)
    db.add(new_reminders)
    db.commit()
    db.refresh(new_reminders)
    reminders_inserted_record = new_reminders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_inserted_record": reminders_inserted_record},
    }
    return res


async def post_tasks(
    request: Request,
    db: Session,
    raw_data: schemas.PostTasks,
):
    user_id: Union[int, float] = raw_data.user_id
    area_id: Union[int, float] = raw_data.area_id
    project_id: Union[int, float] = raw_data.project_id
    title: str = raw_data.title
    description: str = raw_data.description
    due_at: str = convert_to_datetime(raw_data.due_at)
    priority_level: str = raw_data.priority_level
    is_completed: Union[int, float] = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "due_at": due_at,
        "area_id": area_id,
        "user_id": user_id,
        "created_at": created_at,
        "project_id": project_id,
        "description": description,
        "is_completed": is_completed,
        "priority_level": priority_level,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def get_integrations(request: Request, db: Session):

    query = db.query(models.Integrations)

    integrations_all = query.all()
    integrations_all = (
        [new_data.to_dict() for new_data in integrations_all]
        if integrations_all
        else integrations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integrations_all": integrations_all},
    }
    return res


async def delete_integrations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Integrations)
    query = query.filter(and_(models.Integrations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        integrations_deleted = record_to_delete.to_dict()
    else:
        integrations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integrations_deleted": integrations_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_reminders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))

    reminders_one = query.first()

    reminders_one = (
        (
            reminders_one.to_dict()
            if hasattr(reminders_one, "to_dict")
            else vars(reminders_one)
        )
        if reminders_one
        else reminders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_one": reminders_one},
    }
    return res


async def delete_tasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def delete_reminders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reminders_deleted = record_to_delete.to_dict()
    else:
        reminders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_deleted": reminders_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    timezone: str = raw_data.timezone
    is_pro_user: Union[int, float] = raw_data.is_pro_user
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "timezone": timezone,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_pro_user": is_pro_user,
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


async def post_subtasks(
    request: Request,
    db: Session,
    raw_data: schemas.PostSubtasks,
):
    task_id: Union[int, float] = raw_data.task_id
    title: str = raw_data.title
    order_index: Union[int, float] = raw_data.order_index
    is_completed: Union[int, float] = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "task_id": task_id,
        "created_at": created_at,
        "order_index": order_index,
        "is_completed": is_completed,
    }
    new_subtasks = models.Subtasks(**record_to_be_added)
    db.add(new_subtasks)
    db.commit()
    db.refresh(new_subtasks)
    subtasks_inserted_record = new_subtasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_inserted_record": subtasks_inserted_record},
    }
    return res


async def delete_subtasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subtasks_deleted = record_to_delete.to_dict()
    else:
        subtasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_deleted": subtasks_deleted},
    }
    return res


async def post_areas(
    request: Request,
    db: Session,
    raw_data: schemas.PostAreas,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    color_hex: str = raw_data.color_hex
    order_index: Union[int, float] = raw_data.order_index
    is_archived: Union[int, float] = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "color_hex": color_hex,
        "created_at": created_at,
        "is_archived": is_archived,
        "order_index": order_index,
    }
    new_areas = models.Areas(**record_to_be_added)
    db.add(new_areas)
    db.commit()
    db.refresh(new_areas)
    areas_inserted_record = new_areas.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"areas_inserted_record": areas_inserted_record},
    }
    return res


async def put_projects_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProjectsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    area_id: Union[int, float] = raw_data.area_id
    name: str = raw_data.name
    description: str = raw_data.description
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "area_id": area_id,
            "user_id": user_id,
            "due_date": due_date,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()

        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def get_integrations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Integrations)
    query = query.filter(and_(models.Integrations.id == id))

    integrations_one = query.first()

    integrations_one = (
        (
            integrations_one.to_dict()
            if hasattr(integrations_one, "to_dict")
            else vars(integrations_one)
        )
        if integrations_one
        else integrations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integrations_one": integrations_one},
    }
    return res


async def get_areas(request: Request, db: Session):

    query = db.query(models.Areas)

    areas_all = query.all()
    areas_all = (
        [new_data.to_dict() for new_data in areas_all] if areas_all else areas_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"areas_all": areas_all},
    }
    return res


async def put_subtasks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSubtasksId,
):
    id: Union[int, float] = raw_data.id
    task_id: Union[int, float] = raw_data.task_id
    title: str = raw_data.title
    order_index: Union[int, float] = raw_data.order_index
    is_completed: Union[int, float] = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))
    subtasks_edited_record = query.first()

    if subtasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "task_id": task_id,
            "created_at": created_at,
            "order_index": order_index,
            "is_completed": is_completed,
        }.items():
            setattr(subtasks_edited_record, key, value)

        db.commit()

        db.refresh(subtasks_edited_record)

        subtasks_edited_record = (
            subtasks_edited_record.to_dict()
            if hasattr(subtasks_edited_record, "to_dict")
            else vars(subtasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_edited_record": subtasks_edited_record},
    }
    return res


async def get_subtasks(request: Request, db: Session):

    query = db.query(models.Subtasks)

    subtasks_all = query.all()
    subtasks_all = (
        [new_data.to_dict() for new_data in subtasks_all]
        if subtasks_all
        else subtasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_all": subtasks_all},
    }
    return res


async def get_tasks(request: Request, db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_tasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_projects(request: Request, db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_subtasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))

    subtasks_one = query.first()

    subtasks_one = (
        (
            subtasks_one.to_dict()
            if hasattr(subtasks_one, "to_dict")
            else vars(subtasks_one)
        )
        if subtasks_one
        else subtasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_one": subtasks_one},
    }
    return res


async def get_areas_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Areas)
    query = query.filter(and_(models.Areas.id == id))

    areas_one = query.first()

    areas_one = (
        (areas_one.to_dict() if hasattr(areas_one, "to_dict") else vars(areas_one))
        if areas_one
        else areas_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"areas_one": areas_one},
    }
    return res


async def get_projects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    timezone: str = raw_data.timezone
    is_pro_user: Union[int, float] = raw_data.is_pro_user
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "timezone": timezone,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_pro_user": is_pro_user,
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


async def put_areas_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAreasId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    color_hex: str = raw_data.color_hex
    order_index: Union[int, float] = raw_data.order_index
    is_archived: Union[int, float] = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Areas)
    query = query.filter(and_(models.Areas.id == id))
    areas_edited_record = query.first()

    if areas_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "color_hex": color_hex,
            "created_at": created_at,
            "is_archived": is_archived,
            "order_index": order_index,
        }.items():
            setattr(areas_edited_record, key, value)

        db.commit()

        db.refresh(areas_edited_record)

        areas_edited_record = (
            areas_edited_record.to_dict()
            if hasattr(areas_edited_record, "to_dict")
            else vars(areas_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"areas_edited_record": areas_edited_record},
    }
    return res


async def post_projects(
    request: Request,
    db: Session,
    raw_data: schemas.PostProjects,
):
    user_id: Union[int, float] = raw_data.user_id
    area_id: Union[int, float] = raw_data.area_id
    name: str = raw_data.name
    description: str = raw_data.description
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "area_id": area_id,
        "user_id": user_id,
        "due_date": due_date,
        "created_at": created_at,
        "description": description,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_integrations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutIntegrationsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    provider_name: str = raw_data.provider_name
    access_token: str = raw_data.access_token
    refresh_token: str = raw_data.refresh_token
    sync_enabled: Union[int, float] = raw_data.sync_enabled
    last_synced_at: str = convert_to_datetime(raw_data.last_synced_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Integrations)
    query = query.filter(and_(models.Integrations.id == id))
    integrations_edited_record = query.first()

    if integrations_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at": created_at,
            "access_token": access_token,
            "sync_enabled": sync_enabled,
            "provider_name": provider_name,
            "refresh_token": refresh_token,
            "last_synced_at": last_synced_at,
        }.items():
            setattr(integrations_edited_record, key, value)

        db.commit()

        db.refresh(integrations_edited_record)

        integrations_edited_record = (
            integrations_edited_record.to_dict()
            if hasattr(integrations_edited_record, "to_dict")
            else vars(integrations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integrations_edited_record": integrations_edited_record},
    }
    return res


async def delete_projects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def put_reminders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRemindersId,
):
    id: Union[int, float] = raw_data.id
    task_id: Union[int, float] = raw_data.task_id
    reminder_type: str = raw_data.reminder_type
    trigger_time: str = convert_to_datetime(raw_data.trigger_time)
    recurrence_rule: str = raw_data.recurrence_rule
    location_data: str = raw_data.location_data
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))
    reminders_edited_record = query.first()

    if reminders_edited_record:
        for key, value in {
            "id": id,
            "task_id": task_id,
            "is_active": is_active,
            "created_at": created_at,
            "trigger_time": trigger_time,
            "location_data": location_data,
            "reminder_type": reminder_type,
            "recurrence_rule": recurrence_rule,
        }.items():
            setattr(reminders_edited_record, key, value)

        db.commit()

        db.refresh(reminders_edited_record)

        reminders_edited_record = (
            reminders_edited_record.to_dict()
            if hasattr(reminders_edited_record, "to_dict")
            else vars(reminders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_edited_record": reminders_edited_record},
    }
    return res


async def put_tasks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTasksId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    area_id: Union[int, float] = raw_data.area_id
    project_id: Union[int, float] = raw_data.project_id
    title: str = raw_data.title
    description: str = raw_data.description
    due_at: str = convert_to_datetime(raw_data.due_at)
    priority_level: str = raw_data.priority_level
    is_completed: Union[int, float] = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "due_at": due_at,
            "area_id": area_id,
            "user_id": user_id,
            "created_at": created_at,
            "project_id": project_id,
            "description": description,
            "is_completed": is_completed,
            "priority_level": priority_level,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()

        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def delete_areas_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Areas)
    query = query.filter(and_(models.Areas.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        areas_deleted = record_to_delete.to_dict()
    else:
        areas_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"areas_deleted": areas_deleted},
    }
    return res


async def get_reminders(request: Request, db: Session):

    query = db.query(models.Reminders)

    reminders_all = query.all()
    reminders_all = (
        [new_data.to_dict() for new_data in reminders_all]
        if reminders_all
        else reminders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_all": reminders_all},
    }
    return res
