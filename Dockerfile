FROM python:3.11-slim

ENV MY_SURNAME=Barylovskyi

WORKDIR /bohdan

COPY task1_env.py .
COPY Barylovskyi.py .

CMD ["/bin/bash"]
