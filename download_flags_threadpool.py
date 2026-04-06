import time
from pathlib import Path
from typing import Callable
from concurrent import futures

from download_flags_sequentially import save_flag, get_flag

DEST_DIR = Path('downloads_via_threadpool')
POP20_CC = ('CN IN US ID BR PK NG BD RU JP'
            ' MX PH VN ET EG DE IR TR CD FR').split()


def download_one(cc: str) -> str:
    img = get_flag(cc)
    save_flag(img, f'{cc}.gif')
    print(cc, end=' ', flush=True)
    return cc


def download_many(cc_list: list[str]) -> int:
    with futures.ThreadPoolExecutor() as executor:  # Instantiate the ThreadPoolExecutor as a context manager
        res = executor.map(download_one, sorted(cc_list))
    return len(list(res))


def main(downloader: Callable[[list[str]], int]) -> None:
    DEST_DIR.mkdir(exist_ok=True)
    start = time.perf_counter()
    downloads_count = downloader(POP20_CC)
    elapsed = time.perf_counter() - start
    print(f'\n{downloads_count} downloads in {elapsed} seconds')


if __name__ == '__main__':
    main(download_many)
