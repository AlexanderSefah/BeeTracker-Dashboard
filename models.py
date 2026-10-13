from sqlalchemy import (
    Column,
    Integer,
    BigInteger,
    Float,
    DateTime,
    ForeignKey,
)

from database import Base


class Bee(Base):
    __tablename__ = "bees"

    bee_id = Column(Integer, primary_key=True)


class BeeFrameObservation(Base):
    __tablename__ = "bee_frame_observation"

    # PostgreSQL/Supabase uses BIGINT.
    # SQLite needs INTEGER for automatic ID generation.
    observation_id = Column(
        BigInteger().with_variant(Integer, "sqlite"),
        primary_key=True,
        autoincrement=True,
    )

    bee_id = Column(
        Integer,
        ForeignKey("bees.bee_id"),
        nullable=False,
    )

    frame = Column(Integer, nullable=False)
    time_stamp = Column(DateTime(timezone=True), nullable=False)

    x_coord = Column(Float)
    y_coord = Column(Float)
    speed = Column(Float)


class BeeSummaryPerMinute(Base):
    __tablename__ = "bees_summary_per_minute"

    bee_id = Column(
        Integer,
        ForeignKey("bees.bee_id"),
        primary_key=True,
    )

    minute_bucket = Column(
        DateTime(timezone=True),
        primary_key=True,
    )

    avg_speed = Column(Float)
    mean_huddling = Column(Float)


class EnvironmentSummaryPerMinute(Base):
    __tablename__ = "environment_summary_per_minute"

    minute_bucket = Column(
        DateTime(timezone=True),
        primary_key=True,
    )

    avg_temp = Column(Float)
    avg_humidity = Column(Float)


class ColonySummaryHourly(Base):
    __tablename__ = "colony_summary_hourly"

    hour_bucket = Column(
        DateTime(timezone=True),
        primary_key=True,
    )

    avg_colony_speed = Column(Float)
    total_huddle_clusters = Column(Integer)
    avg_cluster_size = Column(Float)