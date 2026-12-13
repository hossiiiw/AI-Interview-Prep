from pydantic import BaseModel, Field, ValidationError


class User(BaseModel):
    name: str
    age: int = Field(ge=0, le=120)
    city: str


llm_output = """
{
  "name" : "Ali",
  "age" : 24,
  "city" : "tehran"
}
"""


try:
    user = User.model_validate_json(llm_output)
    print(user)

except ValidationError as err:
    print("Invalid LLM output")
    print(err)



