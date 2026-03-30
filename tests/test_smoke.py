def test_import():
    import kotti_workflow

    assert hasattr(kotti_workflow, "includeme")
