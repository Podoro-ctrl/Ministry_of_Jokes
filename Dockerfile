FROM python:3.10-slim

WORKDIR /app

# Copy requirements first to leverage Docker cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app
COPY . .

# Copy the boot script and ensure it is executable
COPY boot.sh .
RUN chmod +x boot.sh

# Expose the port Flask runs on
EXPOSE 5000

# Command to run the app via the boot script (listening on all interfaces)
CMD ["./boot.sh"]
