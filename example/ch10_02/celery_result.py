from celery.result import AsyncResult
from example.ch10_02.celery_task import celery

if __name__ == "__main__":
    task_id = "ac9618b6-c1d1-43f8-9604-ba81046571e5"  # 복사한 ID
    async_result = AsyncResult(task_id, app=celery)

    if async_result.ready():
        print("✅ 결과:", async_result.result)
    else:
        print("⏳ 아직 결과가 준비되지 않았습니다.")
