from sqlalchemy.orm import Session

from models import Blog
from schemas import BlogCreate, BlogUpdate


def get_blog(db: Session, blog_id: int):
    return db.query(Blog).filter(Blog.id == blog_id).first()


def get_blogs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Blog).offset(skip).limit(limit).all()


def create_blog(db: Session, blog: BlogCreate):
    db_blog = Blog(title=blog.title, description=blog.description, image=blog.image)
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog


def update_blog(db: Session, db_blog: Blog, blog: BlogUpdate):
    if blog.title is not None:
        db_blog.title = blog.title
    if blog.description is not None:
        db_blog.description = blog.description
    if blog.image is not None:
        db_blog.image = blog.image
    
    db.commit()
    db.refresh(db_blog)
    return db_blog


def delete_blog(db: Session, db_blog: Blog):
    db.delete(db_blog)
    db.commit()
    return db_blog
