from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from akatsuki.db.base import Base
from akatsuki.db.models import Membership, Organization, User
from akatsuki.projects.repository import create_project, get_project, list_projects


def make_session():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, expire_on_commit=False)()


def test_project_queries_are_tenant_scoped():
    session = make_session()
    org_a = Organization(name="Agency A", slug="agency-a")
    org_b = Organization(name="Agency B", slug="agency-b")
    session.add_all([org_a, org_b])
    session.commit()
    project = create_project(session, organization_id=org_a.id, name="Client portal")

    assert len(list_projects(session, organization_id=org_a.id)) == 1
    assert list_projects(session, organization_id=org_b.id) == []
    assert get_project(session, organization_id=org_b.id, project_id=project.id) is None
    assert get_project(session, organization_id=org_a.id, project_id=project.id).name == "Client portal"
    session.close()


def test_membership_role_is_persisted():
    session = make_session()
    org = Organization(name="Agency", slug="agency")
    user = User(email="owner@example.test", display_name="Owner")
    session.add_all([org, user])
    session.commit()
    membership = Membership(organization_id=org.id, user_id=user.id, role="owner")
    session.add(membership)
    session.commit()
    assert membership.role == "owner"
    session.close()
