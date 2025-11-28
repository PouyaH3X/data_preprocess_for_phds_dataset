import os
from auto_cropper import cropper
from data_preprocess import batch_process


def run_full_pipeline(
    input_folder: str,
    cropped_output_folder: str = "Cropped",
    final_output_folder: str = "Processed"
):
    print("==== Stage 1: Cropping ====")
    os.makedirs(cropped_output_folder, exist_ok=True)

    files = sorted(os.listdir(input_folder))
    for idx, filename in enumerate(files):
        in_path = os.path.join(input_folder, filename)

        if not os.path.isfile(in_path):
            continue

        cropper(
            input_path=in_path,
            index_of_file=str(idx),
            output_folder=cropped_output_folder
        )

    print("\n==== Stage 2: Preprocessing ====")
    os.makedirs(final_output_folder, exist_ok=True)

    batch_process(
        input_folder=cropped_output_folder,
        output_folder=final_output_folder
    )

    print("\n==== DONE ====")


run_full_pipeline(
    input_folder="RawData",
    cropped_output_folder="Cropped",
    final_output_folder="Processed"
)
