import json
from pathlib import Path

import pytest

from cv_data_extractor.types import CVData
from cv_data_extractor.utils import read_pdf_file

from .utils import normalize_text

DATA_DIR = Path(__file__).parent / 'fixtures'
PDF_DATA = [
    (pdf_path, pdf_path.with_suffix('.json'))
    for pdf_path in DATA_DIR.glob('*.pdf')
    if pdf_path.stem != 'cv-3'
]


@pytest.fixture(scope='module', params=PDF_DATA, ids=lambda pair: pair[0].stem)
def data(request) -> tuple[str, CVData]:
    pdf_file_path, json_file_path = request.param
    content = read_pdf_file(pdf_file_path)

    with open(json_file_path, encoding='utf-8') as f:
        return normalize_text(content), json.load(f)


class TestPdfReader:
    """Tests for pdf reader."""

    def test_bio(self, data: tuple[str, CVData]) -> None:
        cv_content, json_data = data
        assert normalize_text(json_data.get('bio')) in cv_content

    def test_skills(self, data: tuple[str, CVData]) -> None:
        cv_content, json_data = data
        for skill in json_data.get('skills'):
            assert skill.lower() in cv_content

    def test_work_experiences(self, data: tuple[str, CVData]) -> None:
        cv_content, json_data = data
        for experience in json_data.get('workExperiences'):
            assert normalize_text(experience.get('company')) in cv_content
            assert normalize_text(experience.get('jobTitle')) in cv_content

            if isinstance(experience.get('jobDescription'), list):
                for description in experience.get('jobDescription'):
                    assert normalize_text(description) in cv_content
            else:
                assert normalize_text(str(experience.get('jobDescription'))) in cv_content
