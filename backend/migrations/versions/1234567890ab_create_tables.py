"""Create tables

Revision ID: 1234567890ab
Revises: 
Create Date: 2025-12-14 19:36:52.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1234567890ab'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create role enum
    role_enum = sa.Enum('super_admin', 'admin', name='role')
    role_enum.create(op.get_bind())

    # Create users table
    op.create_table('users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(length=50), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=False),
        sa.Column('password', sa.String(length=255), nullable=False),
        sa.Column('role', role_enum, nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('username'),
        sa.UniqueConstraint('email')
    )

    # Create cars table
    op.create_table('cars',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('year', sa.Integer(), nullable=True),
        sa.Column('make', sa.String(length=50), nullable=True),
        sa.Column('model', sa.String(length=50), nullable=True),
        sa.Column('vehicle', sa.String(length=100), nullable=True),
        sa.Column('seats', sa.Integer(), nullable=True),
        sa.Column('doors', sa.Integer(), nullable=True),
        sa.Column('drive_type', sa.String(length=50), nullable=True),
        sa.Column('transmission_type', sa.String(length=50), nullable=True),
        sa.Column('fuel_type', sa.String(length=50), nullable=True),
        sa.Column('fuel_economy_highway_l100km', sa.Float(), nullable=True),
        sa.Column('fuel_economy_mixed_l100km', sa.Float(), nullable=True),
        sa.Column('fuel_economy_city_l100km', sa.Float(), nullable=True),
        sa.Column('fuel_capacity_l', sa.Float(), nullable=True),
        sa.Column('weight_kg', sa.Float(), nullable=True),
        sa.Column('length_mm', sa.Integer(), nullable=True),
        sa.Column('width_mm', sa.Integer(), nullable=True),
        sa.Column('height_mm', sa.Integer(), nullable=True),
        sa.Column('wheelbase_mm', sa.Integer(), nullable=True),
        sa.Column('acceleration_0_62_mph', sa.Float(), nullable=True),
        sa.Column('top_speed_kph', sa.Integer(), nullable=True),
        sa.Column('engine_displacement_cc', sa.Integer(), nullable=True),
        sa.Column('fuel_economy_highway_mpg', sa.Float(), nullable=True),
        sa.Column('fuel_economy_city_mpg', sa.Float(), nullable=True),
        sa.Column('fuel_economy_mixed_mpg', sa.Float(), nullable=True),
        sa.Column('fuel_capacity_g', sa.Float(), nullable=True),
        sa.Column('weight_lbs', sa.Float(), nullable=True),
        sa.Column('length_in', sa.Float(), nullable=True),
        sa.Column('width_in', sa.Float(), nullable=True),
        sa.Column('height_in', sa.Float(), nullable=True),
        sa.Column('wheelbase_in', sa.Float(), nullable=True),
        sa.Column('top_speed_mph', sa.Integer(), nullable=True),
        sa.Column('engine_displacement_ci', sa.Float(), nullable=True),
        sa.Column('engine_location', sa.String(length=50), nullable=True),
        sa.Column('engine_type', sa.String(length=50), nullable=True),
        sa.Column('engine_l', sa.Float(), nullable=True),
        sa.Column('engine_cylinders', sa.Integer(), nullable=True),
        sa.Column('engine_valves', sa.Integer(), nullable=True),
        sa.Column('engine_valves_per_cyl', sa.Integer(), nullable=True),
        sa.Column('engine_max_power_hp', sa.Integer(), nullable=True),
        sa.Column('engine_max_power_kw', sa.Integer(), nullable=True),
        sa.Column('engine_max_power_ps', sa.Integer(), nullable=True),
        sa.Column('engine_max_power_rpm', sa.Integer(), nullable=True),
        sa.Column('engine_max_torque_nm', sa.Integer(), nullable=True),
        sa.Column('engine_max_torque_lb_ft', sa.Integer(), nullable=True),
        sa.Column('engine_max_torque_kgf_m', sa.Float(), nullable=True),
        sa.Column('engine_max_torque_rpm', sa.Integer(), nullable=True),
        sa.Column('engine_bore_mm', sa.Float(), nullable=True),
        sa.Column('engine_stroke_mm', sa.Float(), nullable=True),
        sa.Column('engine_compression_ratio', sa.Float(), nullable=True),
        sa.Column('country', sa.String(length=50), nullable=True),
        sa.Column('price', sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column('created_by', sa.Integer(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['created_by'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Create images table
    op.create_table('images',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('car_id', sa.Integer(), nullable=False),
        sa.Column('url', sa.String(length=255), nullable=False),
        sa.Column('alt_text', sa.String(length=255), nullable=True),
        sa.Column('is_main', sa.Boolean(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['car_id'], ['cars.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Create testimonials table
    op.create_table('testimonials',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=True),
        sa.Column('message', sa.Text(), nullable=False),
        sa.Column('rating', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    op.drop_table('testimonials')
    op.drop_table('images')
    op.drop_table('cars')
    op.drop_table('users')

    # Drop role enum
    role_enum = sa.Enum('super_admin', 'admin', name='role')
    role_enum.drop(op.get_bind())