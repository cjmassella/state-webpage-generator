#!/usr/bin/env python3

"""CPS121 Project 4

Author: <CJ Massella>
Date:   <submission/completion date here>

This program can be run from the command line with 0, 1, or 2 parameters.
- If no parameters are given then it produces and HTML file for Massachusettes
    using Template 1.
- If one parameter is given it must be a two-letter state code corresponding
    to one of the states in the dbm database (IN, KS, MA, VT).
- If two parameters are given, the first must be a valid two-letter state code
    and the the second is a valid template number (1, 2, 3).

Examples:
   $ python3 project4.py
   $ python3 project4.py KS
   $ python3 project4.py MA 2
"""

import dbm.dumb
import sys

def listMake(value): # Makes a list for the MA1 HTML page
    html = "" #starts with nothing in the list
    items = value.split(",") #breaks the list apart and seperates each name wherever there is a comma

    for item in items: #This adds each item to the list and adds one name at a time
        html = html + "<li>" + item.strip() + "</li>\n" #puts HTML Tags around the name
    
    return html #Returns the new and finished HTML list back

#copy same type of format for B Level requirement
def listRow(value): #makes table rows
    html = "" # starts with nothing in the list
    rows = value.split(",") #seperates each row for the cities
    
    for row in rows: # loop that goes through one row each at a time. In this case one city at a time
        columns = row.split(":") # This line and the  : separates each row. In this case the city name from the population
        html = html + "<tr>" # This is the symbol and starts the table row
        for column in columns: # loop that goes through each column one by one. Each city and the population one by one
            html = html + "<td>" + column.strip() + "</td>" #this adds the table box and adds the city and population into the table box
        
        html = html + "</tr>\n" #this ends the row
        
    return html # this returns all the at the table rows


def createWebPage(stateAbbreviation, templateName, htmlFileName):
    db = dbm.dumb.open("states","r") # makes sure it opens the correct information
    """Create HTML file with state information from template.

    Args:
        stateAbbreviation (str): Two-letter abbreviation of state.
        templateName (str): Path to template HTML file.
            **Note:** This will already have the '.html' extension.
        htmlFileName (str): Path to output HTML file.
            **Note:** This will already have the '.html' extension.
    
    Output:
        Creates HTML file with name stored in htmlFileName.
    """
    # formulas from lab and slides
    file = open(templateName) #Opens the template
    htmlFile = open(htmlFileName, "w")
    lines = file.readlines() #Reads all lines
    for line in lines: # Loop that goes through every line
        parts = line.split("**") # Breaks the line whenever there is 2 stars
        for part in parts: # goes through each and every line of the split/break
            if part == "": # this skips the blank lines and parts
                continue #moves to the next part
            if part[0] == "@": # checks and gets one value and information from the database
                key = part[1:] #removes the @ symbol right above
                value = db[stateAbbreviation + "." + key].decode()#changes and turns the state values into the text
                htmlFile.write(value) #writes the values into the HTML File

            elif part[0] == "[": #checks and gets the list from the database
                key = part[1:] #removes the [ symbol right above
                value = db[stateAbbreviation + "." + key].decode() #changes and turns the database and state values into the text
                htmlFile.write(listMake(value)) #writes the list into the HTML file
            
            elif part[0] == "$": #checks and gets all of the information for the table
                key = part[1:] #removes the $ symbol
                value = db[stateAbbreviation + "." + key].decode()
                htmlFile.write(listRow(value)) #writes the table rows into the HTML File

            else:
                htmlFile.write(part) #writes the normal HTML template that was already there

    db.close() #closes the data
    file.close() #closes the file
    htmlFile.close() #saves and closes the html file





    


# Put your helper functions here as usual


if __name__ == "__main__":
    # Set default state and template
    state = "MA"
    template = 1

    # Override defaults from command line
    if len(sys.argv) > 1:
        state = sys.argv[1].upper()
    if len(sys.argv) > 2:
        template = int(sys.argv[2])

    # Create the web page
    createWebPage(state, f"template{template}.html", f"{state}{template}.html")
