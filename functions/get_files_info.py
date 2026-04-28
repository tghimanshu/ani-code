import os


def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        all_files = []
        for i in os.listdir(target_dir):
            file_path = os.path.join(target_dir, i)
            all_files.append(
                f"- {i}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}"
            )
        start_msg = "Result for current directory:\n"
        return (
            start_msg + "\n".join(all_files)
            if all_files
            else "No files found in the directory."
        )
    except Exception as e:
        return f"Error: {str(e)}"
