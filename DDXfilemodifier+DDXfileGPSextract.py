import os
import csv
# I PART - Numbering Test points sequentially in DDX
# Get the current working directory where this script is located
current_directory = os.path.dirname(os.path.abspath(__file__))

# Define the DDX file name
ddx_file_name = 'TERMINAL 2 Combined.ddx'  # Replace with your actual DDX file name

# Create the full path to the DDX file
ddx_file_path = os.path.join(current_directory, ddx_file_name)

# Reading the original file content
with open(ddx_file_path, 'r', encoding='utf-8') as file:
    file_content = file.readlines()

# Variables to track new sequential numbering
current_test_location = 1

# Revising the file with sequential numbering for "Test Location"
revised_content = []
for line in file_content:
    if line.strip().startswith("[Test Location"):
        revised_content.append(f"[Test Location {current_test_location}]\n")
        current_test_location += 1
    else:
        revised_content.append(line)

# Saving the revised file in the same directory
revised_file_name = 'revised_' + ddx_file_name
revised_file_path = os.path.join(current_directory, revised_file_name)

with open(revised_file_path, 'w', encoding='utf-8') as revised_file:
    revised_file.writelines(revised_content)

print(f"Revised file saved at: {revised_file_path}")
#----------------------------------------------------------------------------
# II PART - Extracting GPS points out of DDX
ddx_file_name = revised_file_name  # Replace with new DDX file name

# Create the full path to the DDX file
ddx_file_path = os.path.join(current_directory, ddx_file_name)

# Output CSV file path
csv_file_path = os.path.join(current_directory, 'gps_locations.csv')

# Variables to track GPS locations
gps_locations = []
i=1

# Reading the original file content and extracting GPS locations
with open(ddx_file_path, 'r', encoding='utf-8') as file:
    for line in file:
        if "GPSLocation" in line:
            # Example line might look like: GPSLocation = 33.93635871,-118.42405867,32.51
            gps_data = line.strip().split('=')[1].strip()  # Extracting the part after '='
            lat, lon, third_value = gps_data.split(',')  # Splitting latitude, longitude, and the third value            
            gps_locations.append((lat.strip(), lon.strip(),i))  # Storing values as a tuple
            i=i+1

# Writing the GPS locations to a CSV file
with open(csv_file_path, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    # Write header
    writer.writerow(['Latitude', 'Longitude', 'Name'])  # Assuming third value could be altitude or other
    # Write each GPS location
    writer.writerows(gps_locations)

print(f"GPS locations have been written to: {csv_file_path}")
