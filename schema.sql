-- USERS TABLE

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(50) DEFAULT 'user'
);


-- LOST ITEMS TABLE

CREATE TABLE lost_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description TEXT,
    lost_date DATE,
    lost_location VARCHAR(255),
    image_url VARCHAR(255),
    status VARCHAR(50) DEFAULT 'Open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- FOUND ITEMS TABLE

CREATE TABLE found_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description TEXT,
    found_date DATE,
    found_location VARCHAR(255),
    image_url VARCHAR(255),
    status VARCHAR(50) DEFAULT 'available',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- CLAIMS TABLE

CREATE TABLE claims (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lost_item_id INTEGER NOT NULL,
    claimant_name VARCHAR(100) NOT NULL,
    claimant_email VARCHAR(100) NOT NULL,
    proof TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (lost_item_id)
    REFERENCES lost_items(id)
);


-- INDEXES

CREATE INDEX idx_user_email
ON users(email);

CREATE INDEX idx_lost_item_category
ON lost_items(category);

CREATE INDEX idx_found_item_category
ON found_items(category);

CREATE INDEX idx_claim_status
ON claims(status);