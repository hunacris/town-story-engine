"""Command-line stand-in for `blender -b`, backed by the Blender Foundation's bpy package."""
import runpy
import sys
import traceback

args = sys.argv[1:]
cut = args.index("--") if "--" in args else len(args)
opts, i = args[:cut], 0
sys.argv = ["blender"] + args
import bpy  # noqa: E402
if "--version" in opts or "-v" in opts:
    print("Blender", bpy.app.version_string)
    sys.exit(0)
bpy.ops.wm.read_factory_settings()
while i < len(opts):
    o = opts[i]
    if o in ("--python", "-P", "--python-expr"):
        i += 1
        try:
            if o == "--python-expr":
                exec(compile(opts[i], "<expr>", "exec"), {"__name__": "__main__"})
            else:
                runpy.run_path(opts[i], run_name="__main__")
        except Exception:
            traceback.print_exc()
            sys.exit(1)
    elif o not in ("-b", "--background", "--factory-startup"):
        sys.exit("blender shim: unsupported option " + o)
    i += 1
