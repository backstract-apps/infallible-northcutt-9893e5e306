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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    target_calories: Union[int, float] = raw_data.target_calories
    macro_ratios: str = raw_data.macro_ratios
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "macro_ratios": macro_ratios,
        "created_at_dt": created_at_dt,
        "target_calories": target_calories,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    target_calories: Union[int, float] = raw_data.target_calories
    macro_ratios: str = raw_data.macro_ratios
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "macro_ratios": macro_ratios,
            "created_at_dt": created_at_dt,
            "target_calories": target_calories,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def post_recipe_ingredients(
    request: Request,
    db: Session,
    raw_data: schemas.PostRecipeIngredients,
):
    recipe_id: Union[int, float] = raw_data.recipe_id
    food_id: Union[int, float] = raw_data.food_id
    quantity_g: float = raw_data.quantity_g
    unit: str = raw_data.unit

    record_to_be_added = {
        "unit": unit,
        "food_id": food_id,
        "recipe_id": recipe_id,
        "quantity_g": quantity_g,
    }
    new_recipe_ingredients = models.RecipeIngredients(**record_to_be_added)
    db.add(new_recipe_ingredients)
    db.commit()
    # db.refresh(new_recipe_ingredients)
    recipe_ingredients_inserted_record = new_recipe_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recipe_ingredients_inserted_record": recipe_ingredients_inserted_record
        },
    }
    return res


async def get_foods_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Foods)
    query = query.filter(and_(models.Foods.id == id))

    foods_one = query.first()

    foods_one = (
        (foods_one.to_dict() if hasattr(foods_one, "to_dict") else vars(foods_one))
        if foods_one
        else foods_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_one": foods_one},
    }
    return res


async def post_foods(
    request: Request,
    db: Session,
    raw_data: schemas.PostFoods,
):
    name: str = raw_data.name
    calories_per_100g: float = raw_data.calories_per_100g
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carb_g: float = raw_data.carb_g

    record_to_be_added = {
        "name": name,
        "fat_g": fat_g,
        "carb_g": carb_g,
        "protein_g": protein_g,
        "calories_per_100g": calories_per_100g,
    }
    new_foods = models.Foods(**record_to_be_added)
    db.add(new_foods)
    db.commit()
    # db.refresh(new_foods)
    foods_inserted_record = new_foods.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_inserted_record": foods_inserted_record},
    }
    return res


async def put_foods_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFoodsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    calories_per_100g: float = raw_data.calories_per_100g
    protein_g: float = raw_data.protein_g
    fat_g: float = raw_data.fat_g
    carb_g: float = raw_data.carb_g

    query = db.query(models.Foods)
    query = query.filter(and_(models.Foods.id == id))
    foods_edited_record = query.first()

    if foods_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "fat_g": fat_g,
            "carb_g": carb_g,
            "protein_g": protein_g,
            "calories_per_100g": calories_per_100g,
        }.items():
            setattr(foods_edited_record, key, value)

        db.commit()

        # db.refresh(foods_edited_record)

        foods_edited_record = (
            foods_edited_record.to_dict()
            if hasattr(foods_edited_record, "to_dict")
            else vars(foods_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_edited_record": foods_edited_record},
    }
    return res


async def delete_foods_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Foods)
    query = query.filter(and_(models.Foods.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        foods_deleted = record_to_delete.to_dict()
    else:
        foods_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_deleted": foods_deleted},
    }
    return res


async def get_recipes(request: Request, db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def post_daily_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostDailyLogs,
):
    user_id: Union[int, float] = raw_data.user_id
    log_date_dt: str = convert_to_datetime(raw_data.log_date_dt)
    meal_type: str = raw_data.meal_type
    calories_consumed: Union[int, float] = raw_data.calories_consumed
    protein_g: float = raw_data.protein_g

    record_to_be_added = {
        "user_id": user_id,
        "meal_type": meal_type,
        "protein_g": protein_g,
        "log_date_dt": log_date_dt,
        "calories_consumed": calories_consumed,
    }
    new_daily_logs = models.DailyLogs(**record_to_be_added)
    db.add(new_daily_logs)
    db.commit()
    # db.refresh(new_daily_logs)
    daily_logs_inserted_record = new_daily_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_inserted_record": daily_logs_inserted_record},
    }
    return res


async def put_daily_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDailyLogsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    log_date_dt: str = convert_to_datetime(raw_data.log_date_dt)
    meal_type: str = raw_data.meal_type
    calories_consumed: Union[int, float] = raw_data.calories_consumed
    protein_g: float = raw_data.protein_g

    query = db.query(models.DailyLogs)
    query = query.filter(and_(models.DailyLogs.id == id))
    daily_logs_edited_record = query.first()

    if daily_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "meal_type": meal_type,
            "protein_g": protein_g,
            "log_date_dt": log_date_dt,
            "calories_consumed": calories_consumed,
        }.items():
            setattr(daily_logs_edited_record, key, value)

        db.commit()

        # db.refresh(daily_logs_edited_record)

        daily_logs_edited_record = (
            daily_logs_edited_record.to_dict()
            if hasattr(daily_logs_edited_record, "to_dict")
            else vars(daily_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_edited_record": daily_logs_edited_record},
    }
    return res


async def delete_daily_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DailyLogs)
    query = query.filter(and_(models.DailyLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        daily_logs_deleted = record_to_delete.to_dict()
    else:
        daily_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_deleted": daily_logs_deleted},
    }
    return res


async def get_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def post_recipes(
    request: Request,
    db: Session,
    raw_data: schemas.PostRecipes,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    instructions: str = raw_data.instructions
    total_calories: Union[int, float] = raw_data.total_calories
    is_public: Union[int, float] = raw_data.is_public

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "is_public": is_public,
        "instructions": instructions,
        "total_calories": total_calories,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    # db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def put_recipe_ingredients_recipe_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRecipeIngredientsRecipeId,
):
    recipe_id: Union[int, float] = raw_data.recipe_id
    food_id: Union[int, float] = raw_data.food_id
    quantity_g: float = raw_data.quantity_g
    unit: str = raw_data.unit

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))
    recipe_ingredients_edited_record = query.first()

    if recipe_ingredients_edited_record:
        for key, value in {
            "unit": unit,
            "food_id": food_id,
            "recipe_id": recipe_id,
            "quantity_g": quantity_g,
        }.items():
            setattr(recipe_ingredients_edited_record, key, value)

        db.commit()

        # db.refresh(recipe_ingredients_edited_record)

        recipe_ingredients_edited_record = (
            recipe_ingredients_edited_record.to_dict()
            if hasattr(recipe_ingredients_edited_record, "to_dict")
            else vars(recipe_ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_edited_record": recipe_ingredients_edited_record},
    }
    return res


async def delete_recipe_ingredients_recipe_id(
    request: Request, db: Session, recipe_id: Union[int, float]
):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipe_ingredients_deleted = record_to_delete.to_dict()
    else:
        recipe_ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_deleted": recipe_ingredients_deleted},
    }
    return res


async def get_daily_logs(request: Request, db: Session):

    query = db.query(models.DailyLogs)

    daily_logs_all = query.all()
    daily_logs_all = (
        [new_data.to_dict() for new_data in daily_logs_all]
        if daily_logs_all
        else daily_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_all": daily_logs_all},
    }
    return res


async def get_recipe_ingredients(request: Request, db: Session):

    query = db.query(models.RecipeIngredients)

    recipe_ingredients_all = query.all()
    recipe_ingredients_all = (
        [new_data.to_dict() for new_data in recipe_ingredients_all]
        if recipe_ingredients_all
        else recipe_ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_all": recipe_ingredients_all},
    }
    return res


async def get_daily_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DailyLogs)
    query = query.filter(and_(models.DailyLogs.id == id))

    daily_logs_one = query.first()

    daily_logs_one = (
        (
            daily_logs_one.to_dict()
            if hasattr(daily_logs_one, "to_dict")
            else vars(daily_logs_one)
        )
        if daily_logs_one
        else daily_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_one": daily_logs_one},
    }
    return res


async def delete_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def get_recipe_ingredients_recipe_id(
    request: Request, db: Session, recipe_id: Union[int, float]
):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    recipe_ingredients_one = query.first()

    recipe_ingredients_one = (
        (
            recipe_ingredients_one.to_dict()
            if hasattr(recipe_ingredients_one, "to_dict")
            else vars(recipe_ingredients_one)
        )
        if recipe_ingredients_one
        else recipe_ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_one": recipe_ingredients_one},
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


async def put_recipes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRecipesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    instructions: str = raw_data.instructions
    total_calories: Union[int, float] = raw_data.total_calories
    is_public: Union[int, float] = raw_data.is_public

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "is_public": is_public,
            "instructions": instructions,
            "total_calories": total_calories,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()

        # db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def post_admin_create(
    request: Request,
    db: Session,
    raw_data: schemas.PostAdminCreate,
):
    email: str = raw_data.email

    record_to_be_added = {"email": email}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    insert_records = new_users.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"insert_records": insert_records},
    }
    return res


async def get_foods(request: Request, db: Session):

    query = db.query(models.Foods)

    foods_all = query.all()
    foods_all = (
        [new_data.to_dict() for new_data in foods_all] if foods_all else foods_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_all": foods_all},
    }
    return res
