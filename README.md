# IIPL CRM Dashboard

A comprehensive, modern dashboard for analyzing and managing IIPL inquiry data with advanced search, filtering, and visualization capabilities.

## 🌟 Features

### **Data Management**
- ✅ **2,691+ Inquiry Records** - Complete CRM data from Excel
- 🔍 **Advanced Search** - Search across inquiry ID, client, architect, sector, and more
- 🎯 **Multi-Filter System** - Filter by status, sector, type, and priority
- 📊 **Real-time Statistics** - Live counts for total, awarded, estimation, and dropped inquiries
- 📄 **Pagination** - Smooth navigation through large datasets (20 records per page)

### **User Experience**
- 🎨 **Premium Dark Theme** - Modern glassmorphism design with vibrant gradients
- ⚡ **Lightning Fast** - Optimized performance with debounced search
- 📱 **Fully Responsive** - Works perfectly on desktop, tablet, and mobile
- 🎭 **Smooth Animations** - Micro-interactions and transitions throughout
- 💫 **Interactive UI** - Hover effects, loading states, and visual feedback

### **Data Visualization**
- 📈 **Statistics Cards** - Animated counters with color-coded categories
- 📋 **Data Table** - Sortable, filterable table with status badges
- 🔎 **Detail Modal** - Comprehensive view of each inquiry with revision history
- 💰 **Currency Formatting** - Indian Rupee (₹) formatting for amounts
- 📅 **Date Formatting** - Clean, readable date displays

### **Export & Actions**
- 📥 **CSV Export** - Export filtered data to CSV format
- 🔄 **Refresh Data** - Reload data from source
- 🎯 **Reset Filters** - One-click filter reset

## 📁 Project Structure

```
d:/data/
├── index.html              # Main dashboard HTML
├── styles.css              # Premium dark theme CSS with glassmorphism
├── script.js               # Core functionality and data handling
├── iipl_data.json          # Converted inquiry data (2,691 records)
├── run_dashboard.py        # Local server to run the dashboard
├── analyze_excel.py        # Excel analysis script
├── convert_to_json.py      # Excel to JSON converter
└── IIPL - CRM (Ap25-Ma26) (3).xlsx  # Original Excel file
```

## 🚀 Quick Start

### Method 1: Using Python Server (Recommended)

1. **Run the dashboard server:**
   ```bash
   python run_dashboard.py
   ```

2. The dashboard will automatically open in your default browser at `http://localhost:8000`

3. Press `Ctrl+C` to stop the server when done

### Method 2: Direct File Access

Simply open `index.html` in your web browser. Note: Some features may require a local server.

## 📊 Data Overview

The dashboard displays data from the IIPL CRM Excel file with the following structure:

### **Key Fields:**
- **Enquiry Status** - MAIN, ADDTL
- **Inquiry ID** - Project/inquiry identifier
- **Priority (FAVOUR)** - HIGH, NEUTRAL
- **Status** - Awarded, Dropped, Estimation Sent, Lead
- **Type** - ARCHITECT, PMC, DIRECT CLIENT
- **Sector** - Residential, WorkSpace, Hotel, Commercial
- **Dates** - Inquiry, Estimation, Awarded dates
- **Amounts** - Estimation amounts with revision history (R0-R16)
- **Contacts** - Client details, Architect firm, Architect details
- **Updates** - Project updates and notes

### **Statistics:**
- **Total Inquiries:** 2,691 records
- **Status Breakdown:** Awarded, Dropped, Estimation Sent, Leads
- **Revision Tracking:** Up to 17 revisions per inquiry (R0-R16)

## 🎨 Design Features

### **Color Palette:**
- **Primary Gradient:** Purple to Pink (#667eea → #764ba2)
- **Success Gradient:** Teal to Green (#11998e → #38ef7d)
- **Warning Gradient:** Pink to Red (#f093fb → #f5576c)
- **Info Gradient:** Blue to Cyan (#4facfe → #00f2fe)

### **Visual Elements:**
- Glassmorphism cards with backdrop blur
- Animated gradient backgrounds
- Smooth transitions and hover effects
- Status badges with color coding
- Priority indicators
- Loading animations
- Modal overlays

## 🔧 Technical Details

### **Technologies Used:**
- **HTML5** - Semantic structure
- **CSS3** - Modern styling with custom properties, gradients, animations
- **Vanilla JavaScript** - No frameworks, pure performance
- **Python** - Data processing and local server

### **Browser Compatibility:**
- ✅ Chrome/Edge (Recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Opera

### **Performance:**
- Debounced search (300ms delay)
- Pagination for large datasets
- Optimized rendering
- Efficient filtering algorithms

## 📖 Usage Guide

### **Searching:**
1. Use the search bar to find inquiries by any text field
2. Search is case-insensitive and searches across multiple fields
3. Results update automatically as you type (with 300ms debounce)

### **Filtering:**
1. Use dropdown filters to narrow down results:
   - **Status:** Awarded, Dropped, Estimation Sent, Lead
   - **Sector:** Residential, WorkSpace, Hotel, Commercial
   - **Type:** Architect, PMC, Direct Client
   - **Priority:** High, Neutral
2. Combine multiple filters for precise results
3. Click "Reset" to clear all filters

### **Viewing Details:**
1. Click the "View" button on any inquiry row
2. A modal will open showing complete inquiry details
3. View revision history with amounts and dates
4. Click the X button or press Escape to close

### **Exporting Data:**
1. Apply desired filters/search
2. Click the export button (download icon) in the header
3. A CSV file will be downloaded with filtered data
4. Filename format: `IIPL_CRM_Export_YYYY-MM-DD.csv`

### **Pagination:**
- Navigate through pages using the pagination controls
- Shows 20 records per page
- Jump to first/last page or navigate sequentially
- Current page is highlighted

## 🔄 Data Updates

To update the dashboard with new Excel data:

1. **Replace the Excel file** with the new version
2. **Run the converter:**
   ```bash
   python convert_to_json.py
   ```
3. **Refresh the dashboard** or click the refresh button

## 🎯 Key Metrics Tracked

- **Total Inquiries:** All records in the system
- **Awarded:** Successfully won projects
- **Estimations Sent:** Quotes provided to clients
- **Dropped:** Lost opportunities
- **Conversion Rate:** Awarded / Total Inquiries
- **Drop Rate:** Dropped / Total Inquiries

## 🌐 SEO & Accessibility

- Semantic HTML5 structure
- Proper heading hierarchy
- Meta descriptions
- ARIA labels where needed
- Keyboard navigation support
- Screen reader friendly

## 📝 Notes

- All amounts are displayed in Indian Rupees (₹)
- Dates are formatted as "MMM DD, YYYY"
- The dashboard is read-only (no data modification)
- Data is loaded from `iipl_data.json`
- Original Excel file is preserved

## 🎨 Customization

To customize the theme, edit the CSS variables in `styles.css`:

```css
:root {
    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --bg-primary: #0f0f23;
    --text-primary: #ffffff;
    /* ... more variables */
}
```

## 🐛 Troubleshooting

**Dashboard not loading?**
- Ensure `iipl_data.json` exists in the same directory
- Check browser console for errors
- Try using the Python server method

**Data not showing?**
- Verify the JSON file was generated correctly
- Check if the Excel file is in the correct location
- Run `python convert_to_json.py` again

**Filters not working?**
- Clear browser cache
- Check if JavaScript is enabled
- Try a different browser

## 📧 Support

For issues or questions, refer to the original Excel file structure or contact the development team.

---

**Created with ❤️ for IIPL CRM Management**

*Last Updated: December 2025*
