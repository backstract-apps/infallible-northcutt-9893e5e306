from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    target_calories: Optional[Union[int, float]]=None
    macro_ratios: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    target_calories: Optional[Union[int, float]]=None
    macro_ratios: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Foods(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[float]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carb_g: Optional[float]=None


class ReadFoods(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[float]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carb_g: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None


class ReadRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_id: int
    quantity_g: Optional[float]=None
    unit: Optional[str]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_id: int
    quantity_g: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class DailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None


class ReadDailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    target_calories: Optional[Union[int, float]]=None
    macro_ratios: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    target_calories: Optional[Union[int, float]]=None
    macro_ratios: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Union[int, float] = Field(...)
    food_id: Union[int, float] = Field(...)
    quantity_g: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoods(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[Any]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carb_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories_per_100g: Optional[Any]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carb_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDailyLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Union[int, float] = Field(...)
    food_id: Union[int, float] = Field(...)
    quantity_g: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostAdminCreate(BaseModel):
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodsIdQueryParams(BaseModel):
    """Query parameter validation for get_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodsIdQueryParams(BaseModel):
    """Query parameter validation for delete_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
