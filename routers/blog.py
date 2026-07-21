from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from crud import create_blog, delete_blog, get_blog, get_blogs, update_blog
from database import get_db
from schemas import BlogCreate, BlogResponse, BlogUpdate

router = APIRouter(prefix="/blogs", tags=["blogs"])


@router.get("/", response_model=List[BlogResponse], status_code=status.HTTP_200_OK)
def read_blogs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_blogs(db=db, skip=skip, limit=limit)


@router.post("/create", response_model=BlogResponse, status_code=status.HTTP_201_CREATED)
def create_blog_endpoint(blog: BlogCreate, db: Session = Depends(get_db)):
    return create_blog(db=db, blog=blog)


@router.get("/{blog_id}", response_model=BlogResponse, status_code=status.HTTP_200_OK)
def read_blog(blog_id: int, db: Session = Depends(get_db)):
    db_blog = get_blog(db=db, blog_id=blog_id)
    if db_blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    return db_blog


@router.put("/update/{blog_id}", response_model=BlogResponse, status_code=status.HTTP_200_OK)
def update_blog_endpoint(blog_id: int, blog: BlogUpdate, db: Session = Depends(get_db)):
    db_blog = get_blog(db=db, blog_id=blog_id)
    if db_blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    return update_blog(db=db, db_blog=db_blog, blog=blog)


@router.delete("/delete/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog_endpoint(blog_id: int, db: Session = Depends(get_db)):
    db_blog = get_blog(db=db, blog_id=blog_id)
    if db_blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    delete_blog(db=db, db_blog=db_blog)
    return None
