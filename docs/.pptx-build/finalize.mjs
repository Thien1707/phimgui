import path from "node:path";
import { pathToFileURL } from "node:url";

const workspaceDir = "D:/PHIMHAY-GUI";
const buildDir = "D:/PHIMHAY-GUI/docs/.pptx-build";
const skillDir = "C:/Users/Asus/.codex/plugins/cache/openai-primary-runtime/presentations/26.1130.11929/skills/presentations";
const finalPath = "D:/PHIMHAY-GUI/docs/PHIMHAY_Project_Presentation.pptx";
const candidatePath = path.join(buildDir, "candidate.pptx");
const pythonExecutable = "C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe";
const { finalizePresentation } = await import(pathToFileURL(
  path.join(skillDir, "container_tools/artifact_tool_utils.mjs"),
).href);

const result = await finalizePresentation({
  explicitTotalSlideCount: 14,
  maxTotalSlideCount: 15,
  workspaceDir,
  candidatePath,
  finalPath,
  pythonExecutable,
  integrityValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_package_integrity.py"),
  layoutValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_layout_geometry.py"),
  layoutArgs: ["--expected-slide-size-emu", "12192000,6858000", "--validate-bullet-geometry"],
  requiredNativeTableOwnerSlides: [],
  requiredNativeChartOwnerSlides: [],
  fontPolicy: { basis: "design", families: ["Arial"] },
  verifyArtifactToolImport: true,
  receiptPath: path.join(workspaceDir, ".pptx-validation.json"),
});

process.stdout.write(JSON.stringify(result, null, 2));
