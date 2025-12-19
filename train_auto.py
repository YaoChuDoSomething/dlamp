import logging
from pathlib import Path

import hydra
from omegaconf import DictConfig, OmegaConf

from src.managers import DataManager
from src.models import get_builder
from src.utils import DataCompose

log = logging.getLogger(__name__)


@hydra.main(version_base=None, config_path="config", config_name="train_pangu")
def main(cfg: DictConfig) -> None:
    hydra_oup_dir = Path(hydra.core.hydra_config.HydraConfig.get().runtime.output_dir)
    log.info(f"Working directory: {Path.cwd()}")
    log.info(f"Output directory: {hydra_oup_dir}")

    # prevent access to non-existing keys
    OmegaConf.set_struct(cfg, True)

    # prepare data
    data_list = DataCompose.from_config(cfg.data.train_data)
    data_manager = DataManager(data_list, **cfg.data, **cfg.lightning)

    # Note: validation logic runs via trainer, no need to manually setup here.
    # Manual setup('test') is removed to support CPU/Data-less environments.

    # model
    model_builder = get_builder(cfg.model.model_name)(
        hydra_oup_dir,
        data_list,
        image_shape=data_manager.image_shape,
        add_time_features=cfg.data.add_time_features,
        **cfg.model,
        **cfg.lightning,
    )

    # Decoupling: Build model without relying on test_dataloader for initialization
    model = model_builder.build_model(test_dataloader=None)

    # trainer
    wandb_logger = model_builder.wandb_logger()
    wandb_logger.watch(model, log="all")

    # Specific CPU/Auto Configuration:
    # 1. Use accelerator="auto" (Prefers GPU, falls back to CPU)
    # 2. Enable "simple" profiler for benchmarking
    trainer = model_builder.build_trainer(
        wandb_logger, accelerator="auto", devices="auto", profiler="simple"
    )

    # start training
    trainer.fit(
        model,
        data_manager,
        ckpt_path=getattr(cfg.lightning, "resume_from_checkpoint", None),
    )


if __name__ == "__main__":
    main()
