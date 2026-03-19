import os
from vastai import Worker, WorkerConfig, HandlerConfig, BenchmarkConfig, LogActionConfig

TARGET_PORT = int(os.environ.get("FORWARD_PORT", 8000))

universal_handler = HandlerConfig(
    route="/",
    allow_parallel_requests=True,
    workload_calculator=lambda payload: 1.0,
    benchmark_config=BenchmarkConfig(
        dataset=[{"test": "warmup"}],
        runs=1,
        concurrency=1,
    )
)

worker_config = WorkerConfig(
    model_server_url="http://127.0.0.1",
    model_server_port=TARGET_PORT,
    model_log_file="/root/proxy_trigger.log", 
    handlers=[universal_handler],
    log_action_config=LogActionConfig(
        on_load=["SERVER_IS_READY"], 
    )
)

if __name__ == "__main__":
    Worker(worker_config).run()
