FROM python:3.11

WORKDIR /app/baseline

RUN pip install --upgrade pip
COPY ./requirements.txt /app/baseline
RUN pip install -r requirements.txt
COPY . /app/baseline/

ENV FLASK_APP=main.py
ENV FLASK_ENV=development

EXPOSE 5001

#CMD ["flask", "run", "--host=0.0.0.0", "--port=5001"]

CMD ["gunicorn", "--workers=2", "main:app", "--bind=0.0.0.0:5001"]