const express = require('express');
const fs = require('fs');
const path = require('path');
const cors = require('cors');

const app = express();
const port = 3030;

app.use(cors());
app.use(express.json());

// Load data files from data directory
const reviewsPath = path.join(__dirname, 'data', 'reviews.json');
const dealershipsPath = path.join(__dirname, 'data', 'dealerships.json');

let reviewsData = JSON.parse(fs.readFileSync(reviewsPath, 'utf8')).reviews;
let dealershipsData = JSON.parse(fs.readFileSync(dealershipsPath, 'utf8')).dealerships;

app.get('/', (req, res) => {
  res.send("Welcome to the Dealerships Database API");
});

// Express route to fetch all reviews
app.get('/fetchReviews', (req, res) => {
  res.json(reviewsData);
});

// Express route to fetch reviews by a particular dealer
app.get('/fetchReviews/dealer/:id', (req, res) => {
  const dealerId = parseInt(req.params.id, 10);
  const reviews = reviewsData.filter(r => r.dealership === dealerId || r.dealership === String(req.params.id));
  res.json(reviews);
});

// Express route to fetch all dealerships
app.get('/fetchDealers', (req, res) => {
  res.json(dealershipsData);
});

// Express route to fetch Dealers by a particular state
app.get('/fetchDealers/:state', (req, res) => {
  const stateQuery = req.params.state.toLowerCase();
  const dealers = dealershipsData.filter(d => d.state && d.state.toLowerCase() === stateQuery);
  res.json(dealers);
});

// Express route to fetch dealer by a particular id
app.get('/fetchDealer/:id', (req, res) => {
  const dealerId = parseInt(req.params.id, 10);
  const dealer = dealershipsData.find(d => d.id === dealerId || String(d.id) === req.params.id);
  if (dealer) {
    res.json(dealer);
  } else {
    res.status(404).json({ error: "Dealer not found" });
  }
});

// Express route to insert review
app.post('/insert_review', (req, res) => {
  const data = req.body;
  const maxId = reviewsData.reduce((max, r) => Math.max(max, r.id || 0), 0);
  const newReview = {
    id: maxId + 1,
    name: data.name,
    dealership: data.dealership,
    review: data.review,
    purchase: data.purchase,
    purchase_date: data.purchase_date,
    car_make: data.car_make,
    car_model: data.car_model,
    car_year: data.car_year
  };
  reviewsData.push(newReview);
  res.json(newReview);
});

app.listen(port, () => {
  console.log(`Database microservice running on http://localhost:${port}`);
});
