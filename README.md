# Streamlit Practice 

A comprehensive collection of Python scripts designed to master [Streamlit](https://streamlit.io/). This repository progresses from basic UI rendering to advanced state management and performance optimization, serving as a practical reference for building data apps.

## Repo Structure

The scripts are numbered sequentially to guide the learning process:

| File | Concept Focus | Description |
| :--- | :--- | :--- |
| **`01_basics.py`** | **Core Rendering** | Fundamental text commands (`st.write`, `st.title`), markdown, and "magic" commands. |
| **`02_widgets.py`** | **Interactivity** | capturing user input via buttons, sliders, checkboxes, and text inputs. |
| **`03_data_display.py`** | **Data Viz** | Rendering interactive DataFrames, static tables, metrics, and native charts. |
| **`04_layouts.py`** | **UI Design** | Organizing applications using Sidebars, Columns, Tabs, and Expanders. |
| **`05_session_state.py`** | **State Management** | Persisting variables across reruns using `st.session_state` and callbacks. |
| **`06_multi_stage_form.py`** | **Advanced Logic** | A "Wizard" style multi-step form implementation demonstrating complex state flow. |
| **`07_caching.py`** | **Performance** | implementing `@st.cache_data` and `@st.cache_resource` to optimize heavy computations. |
| `pyproject.toml` | **Config** | Project metadata and dependency definitions. |
| `uv.lock` | **Lockfile** | Exact dependency versions for reproducible environments. |

---

## Getting Started

### Prerequisites
* **Python 3.8+**
* **[uv](https://github.com/astral-sh/uv)** (Recommended for speed and dependency management)

