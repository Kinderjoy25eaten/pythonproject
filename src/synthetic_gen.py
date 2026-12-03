from sdv.metadata import Metadata
from sdv.single_table import GaussianCopulaSynthesizer


def build_fake_data(data, n):
    meta = Metadata.detect_from_dataframe(
        data=data,
        table_name='health_data'
    )

    copula = GaussianCopulaSynthesizer(meta)
    copula.fit(data)

    fake = copula.sample(num_rows=n)

    return fake, meta