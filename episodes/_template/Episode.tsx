import { registerRoot } from "remotion";
import episode from "./episode.json";
import rig from "../../public/template/puppets/rig.json";
import { episodeRoot } from "../../engine/episode";
import { LEAKS, SHOTS } from "./story";
registerRoot(episodeRoot(episode, SHOTS, { rig, leaks: LEAKS }));
