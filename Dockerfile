FROM public.ecr.aws/lambda/python:3.11

# Install Python deps
COPY requirements.txt .
RUN pip install -r requirements.txt --target "${LAMBDA_TASK_ROOT}"

# Copy app code
COPY app/ ${LAMBDA_TASK_ROOT}/app

# Command for Lambda
CMD ["app.main.handler"]
