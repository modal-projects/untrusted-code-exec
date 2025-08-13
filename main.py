
import modal

app = modal.App("example-exec-fn")


image = modal.Image.debian_slim().add_local_python_source("my_lib")

@app.function(
    image=image,
    restrict_modal_access=True,
    max_inputs=1,
    # "Warm pool of extra containers"
    min_containers=2,
    buffer_containers=2, 
)
def square(code: str):
    import my_lib.foo

    ns = {'foo': my_lib.foo}

    exec(code, ns)

    # IMPORTANT: sanitize this! (I.e. convert it to JSON before leaving the sandbox.)
    return ns["fn"]() 

@app.local_entrypoint()
def main():
    code_str = """
def fn():
    return { "a": foo.my_lib_fn(), "b": 4 }
"""

    print(square.remote(code_str))


