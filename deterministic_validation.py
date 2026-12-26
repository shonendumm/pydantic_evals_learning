from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import Contains, IsInstance, EqualsExpected


dataset = Dataset(
    name='dict_validation',
    cases=[
        Case(inputs={'data': 'required_key present'}, expected_output={'result': 'success'}),
    ],
    evaluators=[
        IsInstance(type_name='dict'), # check output is a dict
        Contains(value='required_key'), # check dict has this key called required_key
        EqualsExpected() # check output is expected_output
    ],
)

def task_fn(input):
    return {'required_key': 'r123',
            'other key': 'abc'}


report = dataset.evaluate_sync(task_fn)

report.print(
    include_input=True,
    include_output=True,
    include_expected_output=True,
)


