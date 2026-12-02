from uuid import UUID
from src.features.questions.application.interfaces.repositories.question_repository import QuestionRepository


class DeleteHiveQuestion:
    """
    Quita la asignación de una pregunta a una colmena.

    - permanent=False (por defecto): soft-delete, marca `is_active = False`.
      La pregunta deja de aparecer en el monitoreo de Maya (que solo trae las
      activas), pero el registro se conserva y puede reactivarse.
    - permanent=True: elimina físicamente el registro de `hive_questions`.
      Por el ForeignKey con ondelete='CASCADE' también se eliminan las
      respuestas de monitoreo asociadas a esa asignación.
    """

    def __init__(self, question_repository: QuestionRepository):
        self.question_repository = question_repository

    def execute(self, hive_question_id: UUID, permanent: bool = False) -> bool:
        entity = self.question_repository.get_hive_question_by_id(hive_question_id)
        if not entity:
            return False

        if permanent:
            return self.question_repository.delete_hive_question(hive_question_id)

        # Ya está desactivada: no hay nada que hacer, pero la operación es exitosa.
        if entity.is_active is False:
            return True

        entity.is_active = False
        updated = self.question_repository.update_hive_question(entity)
        return updated is not None
