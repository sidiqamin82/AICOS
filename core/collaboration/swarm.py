from concurrent.futures import ThreadPoolExecutor


class SwarmExecutor:

    """
    Execute one task using multiple workers.
    """

    def __init__(self, max_workers=8):

        self.max_workers = max_workers

    def execute(
        self,
        workers,
        task,
    ):

        with ThreadPoolExecutor(
            max_workers=self.max_workers
        ) as executor:

            futures = [

                executor.submit(
                    worker,
                    task,
                )

                for worker in workers

            ]

            return [

                f.result()

                for f in futures

            ]