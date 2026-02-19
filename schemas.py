from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    timezone: Optional[str]=None
    is_pro_user: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    timezone: Optional[str]=None
    is_pro_user: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Areas(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadAreas(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_at: Optional[Any]=None
    priority_level: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_at: Optional[Any]=None
    priority_level: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Subtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadSubtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    task_id: Optional[Union[int, float]]=None
    reminder_type: Optional[str]=None
    trigger_time: Optional[Any]=None
    recurrence_rule: Optional[str]=None
    location_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadReminders(BaseModel):
    task_id: Optional[Union[int, float]]=None
    reminder_type: Optional[str]=None
    trigger_time: Optional[Any]=None
    recurrence_rule: Optional[str]=None
    location_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Integrations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    provider_name: Optional[str]=None
    access_token: Optional[str]=None
    refresh_token: Optional[str]=None
    sync_enabled: Optional[Union[int, float]]=None
    last_synced_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadIntegrations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    provider_name: Optional[str]=None
    access_token: Optional[str]=None
    refresh_token: Optional[str]=None
    sync_enabled: Optional[Union[int, float]]=None
    last_synced_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostIntegrations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    provider_name: Optional[str]=None
    access_token: Optional[str]=None
    refresh_token: Optional[str]=None
    sync_enabled: Optional[Union[int, float]]=None
    last_synced_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReminders(BaseModel):
    task_id: Optional[Union[int, float]]=None
    reminder_type: Optional[str]=None
    trigger_time: Optional[str]=None
    recurrence_rule: Optional[str]=None
    location_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_at: Optional[str]=None
    priority_level: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    timezone: Optional[str]=None
    is_pro_user: Optional[Union[int, float]]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAreas(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubtasksId(BaseModel):
    id: Union[int, float] = Field(...)
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    timezone: Optional[str]=None
    is_pro_user: Optional[Union[int, float]]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAreasId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutIntegrationsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    provider_name: Optional[str]=None
    access_token: Optional[str]=None
    refresh_token: Optional[str]=None
    sync_enabled: Optional[Union[int, float]]=None
    last_synced_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: Union[int, float] = Field(...)
    task_id: Optional[Union[int, float]]=None
    reminder_type: Optional[str]=None
    trigger_time: Optional[str]=None
    recurrence_rule: Optional[str]=None
    location_data: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    area_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_at: Optional[str]=None
    priority_level: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteIntegrationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_integrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIntegrationsIdQueryParams(BaseModel):
    """Query parameter validation for get_integrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for get_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAreasIdQueryParams(BaseModel):
    """Query parameter validation for get_areas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAreasIdQueryParams(BaseModel):
    """Query parameter validation for delete_areas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
