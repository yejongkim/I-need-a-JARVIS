"""
JARVIS - 음성 녹음 시스템
화성에서의 생활을 음성으로 기록하는 프로그램
"""

import os
import wave
import datetime
import pyaudio


class VoiceRecorder:
    """음성 녹음을 관리하는 클래스"""

    def __init__(self, records_dir='records'):
        """
        VoiceRecorder 초기화

        Args:
            records_dir: 녹음 파일을 저장할 디렉토리명
        """
        self.records_dir = records_dir
        self.chunk = 1024
        self.sample_format = pyaudio.paInt16
        self.channels = 1
        self.rate = 44100
        self.audio = pyaudio.PyAudio()

        self._create_records_directory()

    def _create_records_directory(self):
        """녹음 파일을 저장할 디렉토리를 생성"""
        if not os.path.exists(self.records_dir):
            os.makedirs(self.records_dir)
            print(f'[INFO] {self.records_dir} 디렉토리를 생성했습니다.')

    def _get_filename(self):
        """
        현재 날짜와 시간을 기반으로 파일명 생성

        Returns:
            str: '년월일-시간분초.wav' 형태의 파일명
        """
        now = datetime.datetime.now()
        filename = now.strftime('%Y%m%d-%H%M%S.wav')
        return os.path.join(self.records_dir, filename)

    def record(self, duration=5):
        """
        음성을 녹음하는 메서드

        Args:
            duration: 녹음 시간 (초 단위, 기본값: 5초)

        Returns:
            str: 저장된 파일의 경로
        """
        print(f'[INFO] {duration}초 동안 녹음을 시작합니다...')

        stream = self.audio.open(
            format=self.sample_format,
            channels=self.channels,
            rate=self.rate,
            frames_per_buffer=self.chunk,
            input=True
        )

        frames = []

        for i in range(0, int(self.rate / self.chunk * duration)):
            data = stream.read(self.chunk)
            frames.append(data)

        stream.stop_stream()
        stream.close()

        print('[INFO] 녹음이 완료되었습니다.')

        filename = self._get_filename()
        self._save_recording(filename, frames)

        return filename

    def _save_recording(self, filename, frames):
        """
        녹음된 데이터를 WAV 파일로 저장

        Args:
            filename: 저장할 파일명
            frames: 녹음된 오디오 데이터
        """
        wf = wave.open(filename, 'wb')
        wf.setnchannels(self.channels)
        wf.setsampwidth(self.audio.get_sample_size(self.sample_format))
        wf.setframerate(self.rate)
        wf.writeframes(b''.join(frames))
        wf.close()

        print(f'[INFO] 파일이 저장되었습니다: {filename}')

    def list_recordings(self, start_date=None, end_date=None):
        """
        특정 날짜 범위의 녹음 파일 목록을 반환 (보너스 과제)

        Args:
            start_date: 시작 날짜 (YYYYMMDD 형식의 문자열)
            end_date: 종료 날짜 (YYYYMMDD 형식의 문자열)

        Returns:
            list: 파일명 리스트
        """
        if not os.path.exists(self.records_dir):
            print('[WARNING] records 디렉토리가 존재하지 않습니다.')
            return []

        all_files = os.listdir(self.records_dir)
        wav_files = [f for f in all_files if f.endswith('.wav')]

        if start_date is None and end_date is None:
            return sorted(wav_files)

        filtered_files = []
        for filename in wav_files:
            file_date = filename.split('-')[0]

            include_file = True
            if start_date and file_date < start_date:
                include_file = False
            if end_date and file_date > end_date:
                include_file = False

            if include_file:
                filtered_files.append(filename)

        return sorted(filtered_files)

    def close(self):
        """PyAudio 종료"""
        self.audio.terminate()


def show_menu():
    """메뉴를 출력하는 함수"""
    print('\n' + '=' * 50)
    print('JARVIS - 음성 녹음 시스템')
    print('=' * 50)
    print('1. 음성 녹음')
    print('2. 녹음 파일 목록 보기')
    print('3. 특정 날짜 범위 녹음 파일 보기')
    print('4. 종료')
    print('=' * 50)


def main():
    """메인 함수"""
    recorder = VoiceRecorder()

    try:
        while True:
            show_menu()
            choice = input('선택하세요: ').strip()

            if choice == '1':
                try:
                    duration = input('녹음 시간을 입력하세요 (초, 기본값: 5): ').strip()
                    duration = int(duration) if duration else 5
                    recorder.record(duration)
                except ValueError:
                    print('[ERROR] 올바른 숫자를 입력해주세요.')
                except Exception as e:
                    print(f'[ERROR] 녹음 중 오류가 발생했습니다: {e}')

            elif choice == '2':
                files = recorder.list_recordings()
                if files:
                    print(f'\n총 {len(files)}개의 녹음 파일이 있습니다:')
                    for idx, filename in enumerate(files, 1):
                        print(f'  {idx}. {filename}')
                else:
                    print('\n[INFO] 녹음 파일이 없습니다.')

            elif choice == '3':
                print('\n날짜 형식: YYYYMMDD (예: 20260526)')
                start_date = input('시작 날짜 (Enter: 처음부터): ').strip()
                end_date = input('종료 날짜 (Enter: 끝까지): ').strip()

                start_date = start_date if start_date else None
                end_date = end_date if end_date else None

                files = recorder.list_recordings(start_date, end_date)
                if files:
                    print(f'\n총 {len(files)}개의 녹음 파일이 있습니다:')
                    for idx, filename in enumerate(files, 1):
                        print(f'  {idx}. {filename}')
                else:
                    print('\n[INFO] 해당 날짜 범위에 녹음 파일이 없습니다.')

            elif choice == '4':
                print('\n[INFO] 프로그램을 종료합니다.')
                break

            else:
                print('\n[ERROR] 올바른 메뉴를 선택해주세요.')

    except KeyboardInterrupt:
        print('\n\n[INFO] 사용자에 의해 프로그램이 중단되었습니다.')
    finally:
        recorder.close()


if __name__ == '__main__':
    main()
