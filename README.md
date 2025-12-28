#  E-Commerce Platform – Cloud SQL & Firestore (GCP)

This project demonstrates a **real-world e-commerce data architecture** using **Google Cloud Platform (GCP)** services.  
It showcases how to choose the right database for the right use case by combining **Firestore (NoSQL)**.

---

##  Project Overview

In a production-grade e-commerce platform, different types of data have different requirements:

- **Transactional data** (orders, payments) → needs consistency & integrity
- **User behavior data** (clicks, logs) → needs scalability & fast writes

This project implements:
- **Cloud SQL** for transactional data
- **Firestore** for user activity and clickstream logs

---

##  Data Storage Design

### 1️. Cloud SQL (MySQL)

**Used for:**
- Orders
- Payments

**Tables:**

#### `orders`
| Column Name | Type |
|------------|------|
| order_id | INT (PK) |
| user_id | VARCHAR |
| order_amount | DECIMAL |
| order_date | DATETIME |

#### `payments`
| Column Name | Type |
|------------|------|
| payment_id | INT (PK) |
| order_id | INT (FK) |
| payment_status | VARCHAR |
| payment_date | DATETIME |

----------------------------------------------------------------------

### 2️. Firestore (NoSQL)

**Used for:**
- User activity logs
- Clickstream data

**Collection:** `user_activity`

**Document Structure:**
```json
{
  "user-id": "U1001",
  "activity": "add-to-cart",
  "category": "electronics",
  "product": "iphone15",
  "page": "/product/iphone15",
  "device": "mobile",
  "timestamp": "2025-01-01T10:30:00Z"
}

-----------------------------------------------------------------

### 3. SQL Query – Total Orders Per User

SELECT user_id, COUNT(order_id) AS total_orders
FROM orders
GROUP BY user_id;

-----------------------------------------------------------------


### 4. NoSQL Query – Last 50 User Activities (Firestore)

activities = (
    db.collection("user_activity")
    .where("user-id", "==", "U1001")
    .order_by("timestamp", direction=firestore.Query.DESCENDING)
    .limit(50)
    .stream()
)

