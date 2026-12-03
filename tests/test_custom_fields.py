"""Tests for custom field tools: manage_fields, manage_fieldsets."""

def get_tool_fn(tool):
    return tool.fn if hasattr(tool, "fn") else tool

class TestManageFields:
    def test_create(self, mock_direct_api):
        from snipeit_mcp import manage_fields, FieldData
        mock_direct_api.create.return_value = {"id": 1, "name": "MAC"}
        result = get_tool_fn(manage_fields)(action="create", field_data=FieldData(name="MAC", element="text"))
        assert result["success"] is True

    def test_create_datetime_picker(self, mock_direct_api):
        from snipeit_mcp import manage_fields, FieldData
        mock_direct_api.create.return_value = {"id": 2}
        result = get_tool_fn(manage_fields)(
            action="create",
            field_data=FieldData(name="Last Serviced", element="datetime_picker", format="DATETIME"),
        )
        assert result["success"] is True
        mock_direct_api.create.assert_called_once_with(
            "fields", {"name": "Last Serviced", "element": "datetime_picker", "format": "DATETIME"}
        )

    def test_create_missing_data(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        result = get_tool_fn(manage_fields)(action="create")
        assert result["success"] is False

    def test_create_missing_required(self, mock_direct_api):
        from snipeit_mcp import manage_fields, FieldData
        result = get_tool_fn(manage_fields)(action="create", field_data=FieldData())
        assert result["success"] is False

    def test_get(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        mock_direct_api.get.return_value = {"id": 1, "name": "MAC"}
        result = get_tool_fn(manage_fields)(action="get", field_id=1)
        assert result["success"] is True

    def test_get_missing_id(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        result = get_tool_fn(manage_fields)(action="get")
        assert result["success"] is False

    def test_list(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        mock_direct_api.list_page.return_value = ([], 0)
        result = get_tool_fn(manage_fields)(action="list")
        assert result["success"] is True

    def test_update(self, mock_direct_api):
        from snipeit_mcp import manage_fields, FieldData
        mock_direct_api.update.return_value = {"id": 1}
        result = get_tool_fn(manage_fields)(action="update", field_id=1, field_data=FieldData(name="Updated"))
        assert result["success"] is True

    def test_update_display_flags(self, mock_direct_api):
        from snipeit_mcp import manage_fields, FieldData
        mock_direct_api.update.return_value = {"id": 1}
        result = get_tool_fn(manage_fields)(
            action="update", field_id=1,
            field_data=FieldData(show_in_listview=True, display_checkout=False),
        )
        assert result["success"] is True
        mock_direct_api.update.assert_called_once_with(
            "fields", 1, {"show_in_listview": True, "display_checkout": False}
        )

    def test_delete(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        mock_direct_api.delete.return_value = {}
        result = get_tool_fn(manage_fields)(action="delete", field_id=1)
        assert result["success"] is True

    def test_associate(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        mock_direct_api._request.return_value = {"status": "success"}
        result = get_tool_fn(manage_fields)(action="associate", field_id=1, fieldset_id=2)
        assert result["success"] is True
        assert result["action"] == "associate"
        mock_direct_api._request.assert_called_once_with(
            "POST", "fields/1/associate", json={"fieldset_id": 2, "required": False}
        )

    def test_associate_required_with_order(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        result = get_tool_fn(manage_fields)(
            action="associate", field_id=1, fieldset_id=2, required=True, order=3
        )
        assert result["success"] is True
        mock_direct_api._request.assert_called_once_with(
            "POST", "fields/1/associate",
            json={"fieldset_id": 2, "required": True, "order": 3}
        )

    def test_associate_missing_ids(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        result = get_tool_fn(manage_fields)(action="associate", field_id=1)
        assert result["success"] is False

    def test_disassociate(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        mock_direct_api._request.return_value = {"status": "success"}
        result = get_tool_fn(manage_fields)(action="disassociate", field_id=1, fieldset_id=2)
        assert result["success"] is True
        assert result["action"] == "disassociate"
        mock_direct_api._request.assert_called_once_with(
            "POST", "fields/1/disassociate", json={"fieldset_id": 2}
        )

    def test_disassociate_missing_ids(self, mock_direct_api):
        from snipeit_mcp import manage_fields
        result = get_tool_fn(manage_fields)(action="disassociate")
        assert result["success"] is False

class TestManageFieldsets:
    def test_create(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets, FieldsetData
        mock_direct_api.create.return_value = {"id": 1, "name": "Hardware"}
        result = get_tool_fn(manage_fieldsets)(action="create", fieldset_data=FieldsetData(name="Hardware"))
        assert result["success"] is True

    def test_create_missing_name(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets, FieldsetData
        result = get_tool_fn(manage_fieldsets)(action="create", fieldset_data=FieldsetData())
        assert result["success"] is False

    def test_get(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        mock_direct_api.get.return_value = {"id": 1, "name": "Hardware"}
        result = get_tool_fn(manage_fieldsets)(action="get", fieldset_id=1)
        assert result["success"] is True

    def test_get_missing_id(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        result = get_tool_fn(manage_fieldsets)(action="get")
        assert result["success"] is False

    def test_list(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        mock_direct_api.list_page.return_value = ([], 0)
        result = get_tool_fn(manage_fieldsets)(action="list")
        assert result["success"] is True

    def test_update(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets, FieldsetData
        mock_direct_api.update.return_value = {"id": 1}
        result = get_tool_fn(manage_fieldsets)(action="update", fieldset_id=1, fieldset_data=FieldsetData(name="Updated"))
        assert result["success"] is True

    def test_delete(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        mock_direct_api.delete.return_value = {}
        result = get_tool_fn(manage_fieldsets)(action="delete", fieldset_id=1)
        assert result["success"] is True

    def test_fields(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        mock_direct_api._request.return_value = {"rows": [{"id": 1, "name": "MAC"}]}
        result = get_tool_fn(manage_fieldsets)(action="fields", fieldset_id=1)
        assert result["success"] is True
        assert result["action"] == "fields"
        assert result["fields"] == [{"id": 1, "name": "MAC"}]
        # Snipe-IT routes fieldsets/{id}/fields as POST only (routes/api.php,
        # api.fieldsets.fields); GET is a 404. See issue #32.
        mock_direct_api._request.assert_called_with("POST", "fieldsets/1/fields")

    def test_fields_missing_id(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        result = get_tool_fn(manage_fieldsets)(action="fields")
        assert result["success"] is False

    def test_reorder(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        mock_direct_api._request.return_value = {"status": "success"}
        result = get_tool_fn(manage_fieldsets)(action="reorder", fieldset_id=1, field_order=[5, 3, 1])
        assert result["success"] is True
        mock_direct_api._request.assert_called_with("POST", "fields/fieldsets/1/order", json={"item": [5, 3, 1]})

    def test_reorder_missing_order(self, mock_direct_api):
        from snipeit_mcp import manage_fieldsets
        result = get_tool_fn(manage_fieldsets)(action="reorder", fieldset_id=1)
        assert result["success"] is False
