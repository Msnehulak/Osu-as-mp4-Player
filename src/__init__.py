import pprint

from . import cli, data_obj, map_generator, osu_math, video_processor


def main():
    args = data_obj.Args()
    cli.main(args)
    print(args.circle_d)

    video_processor.main(args)

    pprint.pprint(args)
