# Test Fix Plan - Results

## Issues Found & Fixed

### 1. `core/ai/engine.py` - `_tool_schema()` method ✅ FIXED

- **Root Cause**: `self.tools.list()` returns `ToolInfo` objects, but code was passing them as `name` to `self.tools.get(name)` which expects a string.
- **Fix**: Changed `for name in self.tools.list(): tool = self.tools.get(name)` to `for tool in self.tools.list():` directly.

### 2. `core/runtime/runtime.py` - Missing "time" tool registration ✅ FIXED

- **Root Cause**: `Runtime.__init__()` never registered a "time" tool.
- **Fix**: Imported `TimeTool` from `core.tools.builtin.time`, created `self.time_tool = TimeTool()` instance, and registered it with name="time".

### 3. `core/plugin/loader.py` - `_register_tool()` method ✅ FIXED

- **Root Cause**: `self.runtime.tools.register(instance)` passed a single object, but `ToolManager.register()` expects `(name, description, category, handler)`.
- **Fix**: Extracted `name`, `description`, `category`, and `handler` from the instance before calling register().

## Steps

- [x] Step 1: Fix `core/ai/engine.py` `_tool_schema()`
- [x] Step 2: Fix `core/runtime/runtime.py` to register "time" tool
- [x] Step 3: Fix `core/plugin/loader.py` `_register_tool()`
- [ ] Step 4: Run tests to verify all fixes (in progress)
