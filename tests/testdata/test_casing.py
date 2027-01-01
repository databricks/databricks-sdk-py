import pytest

from databricks.sdk.casing import Casing


@pytest.mark.parametrize(
    "name, expected",
    [
        ("", ""),
        ("a", "A"),
        ("abc", "Abc"),
        ("Abc", "Abc"),
        ("abc_def", "Abc-Def"),
        ("abc-def", "Abc-Def"),
        ("abcDef", "Abc-Def"),
        ("AbcDef", "Abc-Def"),
        ("content_md5", "Content-Md5"),
        ("x_amz_content_sha256", "X-Amz-Content-Sha256"),
        ("http2_header", "Http2-Header"),
        ("v2_api", "V2-Api"),
    ],
)
def test_to_header_case(name, expected):
    assert Casing.to_header_case(name) == expected
