import time
import logging 
from flask import g

logging.basicConfig(level=logging.INFO)

@app.beforerequest
def beforerequest():
    g.start_time = time.perf_counter()
    
    app.logger.INFO("Request started : method=%s path=%s ", request.methods , request.path)



@app.afterrequest
def afterrequest():
    
    start_time = getattr(
        g,
        "start_time",
        time.perf_counter()
    )

    duration = time.perf_counter() - start_time
      app.logger.info(
        "Request completed: method=%s path=%s status=%s duration_ms=%.2f",
        request.method,
        request.path,
        response.status_code,
        duration * 1000
    )






