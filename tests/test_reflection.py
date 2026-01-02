from evaluation.reflection import reflect

def test_reflection_output():
    reflection = reflect("Machine learning has three main types.")
    assert isinstance(reflection, str)
    assert len(reflection) > 0