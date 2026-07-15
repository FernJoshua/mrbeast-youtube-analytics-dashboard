CREATE TABLE IF NOT EXISTS channel (
    channel_id VARCHAR(100) PRIMARY KEY,
    channel_name TEXT NOT NULL,
    description TEXT,
    subscriber_count BIGINT DEFAULT 0,
    total_views BIGINT DEFAULT 0,
    total_videos BIGINT DEFAULT 0,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS videos (
    video_id VARCHAR(50) PRIMARY KEY,
    channel_id VARCHAR(100) NOT NULL REFERENCES channel(channel_id),
    title TEXT NOT NULL,
    description TEXT,
    published_at TIMESTAMPTZ,
    duration VARCHAR(30),
    view_count BIGINT DEFAULT 0,
    like_count BIGINT DEFAULT 0,
    comment_count BIGINT DEFAULT 0,
    category_id VARCHAR(20),
    tags TEXT,
    thumbnail_url TEXT,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS comments (
    comment_id VARCHAR(100) PRIMARY KEY,
    video_id VARCHAR(50) NOT NULL REFERENCES videos(video_id),
    author_name TEXT,
    comment_text TEXT,
    like_count INTEGER DEFAULT 0,
    published_at TIMESTAMPTZ,
    sentiment_score NUMERIC,
    sentiment_label VARCHAR(20),
    sentiment_analyzed_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS video_features (
    video_id VARCHAR(50) PRIMARY KEY REFERENCES videos(video_id),
    engagement_density NUMERIC,
    likes_per_1k_views NUMERIC,
    comments_per_1k_views NUMERIC,
    like_comment_ratio NUMERIC,
    video_age_days NUMERIC,
    views_per_day NUMERIC,
    virality_score NUMERIC,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS video_sentiment (
    video_id VARCHAR(50) PRIMARY KEY REFERENCES videos(video_id),
    total_comments_analyzed INTEGER,
    positive_comments INTEGER,
    neutral_comments INTEGER,
    negative_comments INTEGER,
    positive_ratio FLOAT,
    neutral_ratio FLOAT,
    negative_ratio FLOAT,
    avg_sentiment_score FLOAT,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE channel
    ADD COLUMN IF NOT EXISTS updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP;

ALTER TABLE videos
    ADD COLUMN IF NOT EXISTS updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP;

ALTER TABLE comments
    ADD COLUMN IF NOT EXISTS updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    ADD COLUMN IF NOT EXISTS sentiment_score NUMERIC,
    ADD COLUMN IF NOT EXISTS sentiment_label VARCHAR(20),
    ADD COLUMN IF NOT EXISTS sentiment_analyzed_at TIMESTAMPTZ;

ALTER TABLE video_features
    ADD COLUMN IF NOT EXISTS video_age_days NUMERIC,
    ADD COLUMN IF NOT EXISTS views_per_day NUMERIC,
    ADD COLUMN IF NOT EXISTS updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP;

CREATE INDEX IF NOT EXISTS idx_videos_channel_id
    ON videos(channel_id);

CREATE INDEX IF NOT EXISTS idx_videos_published_at
    ON videos(published_at);

CREATE INDEX IF NOT EXISTS idx_comments_video_id
    ON comments(video_id);

CREATE INDEX IF NOT EXISTS idx_comments_sentiment_label
    ON comments(sentiment_label);

DROP VIEW IF EXISTS analytics_channel_summary;
DROP VIEW IF EXISTS analytics_comment_sentiment;
DROP VIEW IF EXISTS analytics_video_performance;
CREATE OR REPLACE VIEW analytics_video_performance AS
SELECT
    v.video_id,
    v.channel_id,
    c.channel_name,
    v.title,
    v.description,
    v.published_at,
    v.duration,
    v.category_id,
    v.tags,
    v.thumbnail_url,
    v.view_count,
    v.like_count,
    v.comment_count,
    vf.engagement_density,
    vf.likes_per_1k_views,
    vf.comments_per_1k_views,
    vf.like_comment_ratio,
    vf.video_age_days,
    vf.views_per_day,
    vf.virality_score,
    vs.total_comments_analyzed,
    vs.positive_comments,
    vs.neutral_comments,
    vs.negative_comments,
    vs.positive_ratio,
    vs.neutral_ratio,
    vs.negative_ratio,
    vs.avg_sentiment_score,
    v.updated_at AS video_updated_at,
    vf.updated_at AS features_updated_at,
    vs.updated_at AS sentiment_updated_at
FROM videos v
JOIN channel c
    ON c.channel_id = v.channel_id
LEFT JOIN video_features vf
    ON vf.video_id = v.video_id
LEFT JOIN video_sentiment vs
    ON vs.video_id = v.video_id;

CREATE OR REPLACE VIEW analytics_comment_sentiment AS
SELECT
    cm.comment_id,
    cm.video_id,
    v.title,
    c.channel_name,
    cm.author_name,
    cm.comment_text,
    cm.like_count,
    cm.published_at,
    cm.sentiment_score,
    cm.sentiment_label,
    cm.sentiment_analyzed_at
FROM comments cm
JOIN videos v
    ON v.video_id = cm.video_id
JOIN channel c
    ON c.channel_id = v.channel_id;

CREATE OR REPLACE VIEW analytics_channel_summary AS
SELECT
    c.channel_id,
    c.channel_name,
    c.subscriber_count,
    c.total_views,
    c.total_videos,
    COUNT(v.video_id) AS collected_video_count,
    COALESCE(SUM(v.view_count), 0) AS collected_views,
    COALESCE(SUM(v.like_count), 0) AS collected_likes,
    COALESCE(SUM(v.comment_count), 0) AS collected_comments,
    AVG(vf.virality_score) AS avg_virality_score,
    MAX(vf.virality_score) AS max_virality_score,
    AVG(vs.avg_sentiment_score) AS avg_sentiment_score,
    AVG(vs.positive_ratio) AS avg_positive_ratio,
    AVG(vs.negative_ratio) AS avg_negative_ratio,
    MAX(v.published_at) AS latest_video_published_at
FROM channel c
LEFT JOIN videos v
    ON v.channel_id = c.channel_id
LEFT JOIN video_features vf
    ON vf.video_id = v.video_id
LEFT JOIN video_sentiment vs
    ON vs.video_id = v.video_id
GROUP BY
    c.channel_id,
    c.channel_name,
    c.subscriber_count,
    c.total_views,
    c.total_videos;


SELECT
    video_id,
    title,
    total_comments_analyzed,
    positive_ratio,
    neutral_ratio,
    negative_ratio,
    avg_sentiment_score
FROM analytics_video_performance
WHERE total_comments_analyzed IS NOT NULL
LIMIT 10;

SELECT COUNT(*) FROM video_sentiment;
SELECT * FROM video_sentiment LIMIT 10;