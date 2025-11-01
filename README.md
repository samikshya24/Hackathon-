# CSV File Analyzer Web Application

A simple yet powerful web application that allows users to upload CSV files, analyze data, and visualize it through interactive charts.

## Technologies Used

### Backend
- **Python 3.13.0**: Core programming language
- **Flask**: Web framework for building the application
  - Routes handling
  - Session management
  - File upload processing
  - User authentication
  
- **SQLite**: Database for storing
  - User credentials
  - File metadata
  
- **Pandas**: Data processing library
  - CSV file reading and parsing
  - Data analysis and statistics
  - Data aggregation

- **Plotly**: Data visualization library
  - Interactive charts generation
  - JSON chart data preparation
  
### Frontend
- **HTML5**: Structure and content
- **Bootstrap 5.1.3**: CSS framework for styling
  - Responsive design
  - Grid system
  - Components (cards, forms, alerts)
  - Utilities

- **JavaScript**: Client-side interactivity
  - Chart rendering
  - Interactive features
  - Window resize handling

- **Plotly.js**: Interactive visualization library
  - Bar charts
  - Line charts
  - Zoom functionality
  - Pan functionality
  - Selection tools
  - Responsive charts

### Security Features
- Password hashing using Werkzeug's security functions
- Session-based authentication
- Form validation
- Secure file upload handling

## Core Features

### 1. User Authentication
- User registration with unique username
- Secure password storage with hashing
- Login/logout functionality
- Session management

### 2. File Upload
- CSV file validation
- File metadata storage
- Secure file handling

### 3. Data Analysis
- Row and column count statistics
- Numeric column identification
- Basic statistical calculations
- Data aggregation for visualization

### 4. Data Visualization
- Interactive bar charts
  - Top 10 value counts
  - Zoom capabilities
  - Reset zoom option
  - Hover tooltips
  
- Interactive line charts
  - Data distribution
  - Pan and zoom
  - Selection tools
  - Responsive design

### 5. User Interface
- Responsive dashboard layout
- Clear and intuitive navigation
- Flash messages for user feedback
- Data clearing functionality
- Mobile-friendly design

## Project Structure
```
csv_file/
├── app.py              # Main application file
├── database.db         # SQLite database
├── static/            # Static files (if any)
├── templates/         # HTML templates
│   ├── base.html     # Base template
│   ├── login.html    # Login page
│   ├── register.html # Registration page
│   └── dashboard.html # Main dashboard
└── README.md         # Project documentation
```

## Interactive Features

### Chart Interactivity
- Zoom: Click and drag to zoom into specific areas
- Pan: Click and drag in plot area after zooming
- Reset: Button to reset zoom level
- Tooltips: Hover over data points for details
- Selection: Lasso and box select tools
- Responsive: Charts adjust to window size

### Data Management
- Clear current data
- Upload new files
- View file statistics
- Interactive data exploration

## Security Considerations
- Password hashing for user security
- Session-based authentication
- Input validation
- Secure file handling
- Database query protection

## Future Improvements
- Additional chart types
- Data export functionality
- Advanced data analysis
- User data persistence
- Multiple file comparison
- Custom chart configurations

## Getting Started
1. Install required packages:
   ```bash
   pip install flask pandas plotly werkzeug
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Access the application:
   - Open browser and navigate to http://127.0.0.1:5000
   - Register a new account
   - Login and start analyzing CSV files