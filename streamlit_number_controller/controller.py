import hashlib
import html
import re

import streamlit as st


def number_controller(
    title: str,
    min_value: int,
    max_value: int,
    default_value: int,
    *,
    key: str | None = None,
    step: int = 1,
    minus_icon: str = ":material/remove:",
    plus_icon: str = ":material/add:",
    minus_color: str | None = None,
    plus_color: str | None = None,
    minus_button_color: str | None = None,
    plus_button_color: str | None = None,
) -> int:
    """Render a plus/minus number controller and return the current value."""
    if min_value > max_value:
        raise ValueError("min_value must be less than or equal to max_value")
    if step <= 0:
        raise ValueError("step must be greater than 0")

    control_key = key or _key_from_title(title)
    state_key = f"{control_key}_value"

    if state_key not in st.session_state:
        st.session_state[state_key] = _clamp(default_value, min_value, max_value)

    _inject_icon_color_styles(
        minus_key=f"{control_key}_minus",
        plus_key=f"{control_key}_plus",
        minus_color=minus_color,
        plus_color=plus_color,
        minus_button_color=minus_button_color,
        plus_button_color=plus_button_color,
    )

    with st.container(border=True):
        title_col, minus_col, value_col, plus_col = st.columns(
            [5, 0.85, 1.1, 0.85],
            vertical_alignment="center",
        )

        with title_col:
            st.markdown(
                f"""
                <div style="
                    font-weight: 700;
                    font-size: 1.02rem;
                    line-height: 2.4rem;
                    color: #111827;
                    white-space: nowrap;
                    overflow: hidden;
                    text-overflow: ellipsis;
                ">{html.escape(title)}</div>
                """,
                unsafe_allow_html=True,
            )

        with minus_col:
            st.button(
                "",
                key=f"{control_key}_minus",
                help="Decrease value",
                icon=minus_icon,
                width="stretch",
                type="tertiary",
                on_click=_update_value,
                args=(state_key, -step, min_value, max_value),
            )

        with value_col:
            st.markdown(
                f"""
                <div style="
                    text-align: center;
                    font-size: 1.18rem;
                    font-weight: 800;
                    line-height: 2.4rem;
                    color: #0f172a;
                    font-variant-numeric: tabular-nums;
                ">{st.session_state[state_key]}</div>
                """,
                unsafe_allow_html=True,
            )

        with plus_col:
            st.button(
                "",
                key=f"{control_key}_plus",
                help="Increase value",
                icon=plus_icon,
                width="stretch",
                type="primary",
                on_click=_update_value,
                args=(state_key, step, min_value, max_value),
            )

    return st.session_state[state_key]


def _clamp(value: int, min_value: int, max_value: int) -> int:
    return min(max(value, min_value), max_value)


def _update_value(state_key: str, delta: int, min_value: int, max_value: int) -> None:
    st.session_state[state_key] = _clamp(
        st.session_state[state_key] + delta,
        min_value,
        max_value,
    )


def _inject_icon_color_styles(
    minus_key: str,
    plus_key: str,
    minus_color: str | None,
    plus_color: str | None,
    minus_button_color: str | None,
    plus_button_color: str | None,
) -> None:
    rules = []
    if minus_color is not None:
        minus_class = _streamlit_key_class(minus_key)
        rules.append(
            f".{minus_class} button, .{minus_class} button span "
            f"{{ color: {_valid_css_color(minus_color)} !important; }}"
        )
    if plus_color is not None:
        plus_class = _streamlit_key_class(plus_key)
        rules.append(
            f".{plus_class} button, .{plus_class} button span "
            f"{{ color: {_valid_css_color(plus_color)} !important; }}"
        )
    if minus_button_color is not None:
        minus_class = _streamlit_key_class(minus_key)
        rules.append(
            f".{minus_class} button "
            f"{{ background-color: {_valid_css_color(minus_button_color)} !important; "
            f"border-color: {_valid_css_color(minus_button_color)} !important; }}"
        )
    if plus_button_color is not None:
        plus_class = _streamlit_key_class(plus_key)
        rules.append(
            f".{plus_class} button "
            f"{{ background-color: {_valid_css_color(plus_button_color)} !important; "
            f"border-color: {_valid_css_color(plus_button_color)} !important; }}"
        )

    if rules:
        st.markdown(f"<style>{''.join(rules)}</style>", unsafe_allow_html=True)


def _streamlit_key_class(key: str) -> str:
    return f"st-key-{re.sub(r'[^a-zA-Z0-9_-]', '-', key)}"


def _valid_css_color(color: str) -> str:
    color = color.strip()
    patterns = (
        r"#[0-9a-fA-F]{3,8}",
        r"[a-zA-Z][a-zA-Z0-9_-]*",
        r"(?:rgb|rgba|hsl|hsla)\([0-9.%\s,]+\)",
        r"var\(--[a-zA-Z0-9_-]+\)",
    )
    if any(re.fullmatch(pattern, color) for pattern in patterns):
        return color
    raise ValueError(f"Invalid CSS color: {color}")


def _key_from_title(title: str) -> str:
    key = re.sub(r"[^a-zA-Z0-9_]+", "_", title).strip("_").lower()
    if not key:
        digest = hashlib.sha1(title.encode("utf-8")).hexdigest()[:10]
        return f"number_controller_{digest}"
    return key
