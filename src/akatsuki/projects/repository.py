"""Tenant-scoped project persistence operations.

Callers must obtain organization_id from an authenticated membership context,
never directly from an untrusted request header or body.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from akatsuki.db.models import Project


def create_project(session: Session, *, organization_id: str, name: str, description: str = "") -> Project:
    project = Project(organization_id=organization_id, name=name, description=description)
    session.add(project)
    session.commit()
    session.refresh(project)
    return project


def list_projects(session: Session, *, organization_id: str) -> list[Project]:
    statement = select(Project).where(Project.organization_id == organization_id).order_by(Project.created_at.desc())
    return list(session.scalars(statement).all())


def get_project(session: Session, *, organization_id: str, project_id: str) -> Project | None:
    statement = select(Project).where(
        Project.organization_id == organization_id,
        Project.id == project_id,
    )
    return session.scalar(statement)
