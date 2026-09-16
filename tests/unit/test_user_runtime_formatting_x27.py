"""
Unit tests for user_runtime formatting module.
"""

import pytest
from chorais.runtime.user_runtime.formatting import (
    ColorTag,
    IconTag,
    FormattedText,
    TextFormatter,
    Table,
)


class TestColorTag:
    """Tests for ColorTag enum."""
    
    def test_color_tags_exist(self):
        """Test all color tags exist."""
        assert ColorTag.SUCCESS.value == "success"
        assert ColorTag.ERROR.value == "error"
        assert ColorTag.WARNING.value == "warning"
        assert ColorTag.INFO.value == "info"
        assert ColorTag.DEBUG.value == "debug"
        assert ColorTag.NEUTRAL.value == "neutral"
        assert ColorTag.HIGHLIGHT.value == "highlight"


class TestIconTag:
    """Tests for IconTag enum."""
    
    def test_icon_tags_exist(self):
        """Test all icon tags exist."""
        assert IconTag.CHECK.value == "✓"
        assert IconTag.CROSS.value == "✗"
        assert IconTag.ARROW_RIGHT.value == "→"


class TestFormattedText:
    """Tests for FormattedText."""
    
    def test_formatted_text_creation(self):
        """Test creating formatted text."""
        text = FormattedText(
            text="Hello",
            color=ColorTag.SUCCESS,
            bold=True,
        )
        
        assert text.text == "Hello"
        assert text.color == ColorTag.SUCCESS
        assert text.bold is True
    
    def test_formatted_text_to_dict(self):
        """Test converting to dict."""
        text = FormattedText(
            text="Hello",
            color=ColorTag.SUCCESS,
            icon=IconTag.CHECK,
            bold=True,
            indent_level=1,
        )
        
        data = text.to_dict()
        
        assert data["text"] == "Hello"
        assert data["color"] == "success"
        assert data["icon"] == "✓"
        assert data["bold"] is True
        assert data["indent_level"] == 1
    
    def test_formatted_text_immutable(self):
        """Test that FormattedText is immutable."""
        text = FormattedText(text="Hello")
        
        with pytest.raises(Exception):
            text.text = "Goodbye"


class TestTextFormatter:
    """Tests for TextFormatter."""
    
    def test_formatter_creation(self):
        """Test creating formatter."""
        formatter = TextFormatter(enable_colors=True)
        assert formatter.enable_colors is True
    
    def test_success_text(self):
        """Test success text generation."""
        formatter = TextFormatter()
        text = formatter.success("All good")
        
        assert text.text == "All good"
        assert text.color == ColorTag.SUCCESS
        assert text.icon == IconTag.CHECK
    
    def test_error_text(self):
        """Test error text generation."""
        formatter = TextFormatter()
        text = formatter.error("Error occurred")
        
        assert text.text == "Error occurred"
        assert text.color == ColorTag.ERROR
        assert text.icon == IconTag.CROSS
    
    def test_warning_text(self):
        """Test warning text generation."""
        formatter = TextFormatter()
        text = formatter.warning("Warning")
        
        assert text.color == ColorTag.WARNING
    
    def test_info_text(self):
        """Test info text generation."""
        formatter = TextFormatter()
        text = formatter.info("Information")
        
        assert text.color == ColorTag.INFO
    
    def test_heading_text(self):
        """Test heading text generation."""
        formatter = TextFormatter()
        text = formatter.heading("Title")
        
        assert text.bold is True
        assert text.color == ColorTag.HIGHLIGHT
    
    def test_format_ansi_with_colors(self):
        """Test ANSI formatting with colors enabled."""
        formatter = TextFormatter(enable_colors=True)
        text = FormattedText(
            text="Hello",
            color=ColorTag.SUCCESS,
            bold=True,
        )
        
        result = formatter.format_ansi(text)
        
        assert "Hello" in result
        assert "\033[" in result
    
    def test_format_ansi_without_colors(self):
        """Test ANSI formatting with colors disabled."""
        formatter = TextFormatter(enable_colors=False)
        text = FormattedText(
            text="Hello",
            color=ColorTag.SUCCESS,
            indent_level=1,
        )
        
        result = formatter.format_ansi(text)
        
        assert "Hello" in result
        assert "\033[" not in result


class TestTable:
    """Tests for Table."""
    
    def test_table_creation(self):
        """Test creating table."""
        table = Table(
            headers=["Name", "Status"],
            rows=[
                ["Item1", "OK"],
                ["Item2", "Failed"],
            ],
        )
        
        assert len(table.headers) == 2
        assert len(table.rows) == 2
    
    def test_table_to_dict(self):
        """Test converting table to dict."""
        table = Table(
            headers=["Name", "Status"],
            rows=[["Item1", "OK"]],
            title="Test Table",
        )
        
        data = table.to_dict()
        
        assert data["title"] == "Test Table"
        assert data["headers"] == ["Name", "Status"]
        assert len(data["rows"]) == 1
    
    def test_table_to_markdown(self):
        """Test converting table to markdown."""
        table = Table(
            headers=["Name", "Status"],
            rows=[
                ["Item1", "OK"],
                ["Item2", "Failed"],
            ],
            title="Test Table",
        )
        
        markdown = table.to_markdown()
        
        assert "Test Table" in markdown
        assert "Name" in markdown
        assert "Status" in markdown
        assert "---" in markdown
        assert "Item1" in markdown
