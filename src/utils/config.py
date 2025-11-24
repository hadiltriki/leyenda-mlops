"""
Gestion de la configuration du projet
"""
import yaml
from pathlib import Path
from typing import Dict, Any


class Config:
    """Classe pour charger et gérer la configuration"""
    
    def __init__(self, config_path: str = "config/config.yaml"):
        """
        Initialiser la configuration
        
        Args:
            config_path: Chemin vers le fichier de configuration
        """
        self.config_path = Path(config_path)
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Charger la configuration depuis le fichier YAML"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        
        with open(self.config_path, 'r') as f:
            config = yaml.safe_load(f)
        
        return config
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Récupérer une valeur de configuration
        
        Args:
            key: Clé de configuration (ex: "classification.learning_rate")
            default: Valeur par défaut si la clé n'existe pas
        
        Returns:
            Valeur de configuration
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def __getitem__(self, key: str) -> Any:
        """Accès direct à la configuration via config['key']"""
        return self.get(key)


# Instance globale de configuration
config = Config()