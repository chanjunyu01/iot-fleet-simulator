FROM python:3.13.12-slim-bookworm

WORKDIR /app
RUN groupadd developer && \
    useradd -m -g developer cjy

# install relevant libraries (if necessary)  
COPY ./requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy simulator files and set ownership to cjy and developer group.
COPY --chown=cjy:developer /app/machine_initialisation.py /app/machine_logic.py /app/main.py /app/dashboard.py .

# to flush python script output to the terminal output instead of buffering up
ENV PYTHONUNBUFFERED=1
ENV MACHINE_IDS="DEFAULT_A, DEFAULT_B, DEFAULT_C"

USER cjy
CMD [ "python3", "-m", "streamlit", "run", "/app/dashboard.py", "--server.address=0.0.0.0" ]