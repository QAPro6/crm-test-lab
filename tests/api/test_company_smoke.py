import time
import pytest
from tests.common.request_client import ApiClient


@pytest.mark.smoke
def test_create_query_delete_company(base_url, api_headers, test_context):
    client = ApiClient(base_url, api_headers)
    name = f"AUTO_COMPANY_{int(time.time())}"

    # 1. 创建公司
    create_resp = client.post('/rest/companies', json={'name': name})
    assert create_resp.status_code in (200, 201), create_resp.text
    body = create_resp.json()
    # 从返回数据中提取 company_id，兼容多种嵌套格式
    if 'data' in body:
        inner = body['data']
        if 'createCompany' in inner:
            company_id = inner['createCompany'].get('id')
        else:
            company_id = inner.get('id')
    else:
        company_id = body.get('id')


    test_context['created_ids'].append(company_id)

    # 2. 查询公司
    query_resp = client.get(f'/rest/companies/{company_id}')
    assert query_resp.status_code == 200
    assert name in query_resp.text

    # 3. 删除公司
    delete_resp = client.delete(f'/rest/companies/{company_id}')
    assert delete_resp.status_code in (200, 204)