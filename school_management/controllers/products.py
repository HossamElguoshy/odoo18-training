


from odoo import http
from odoo.http import Response, request
import json

class ProductApi(http.Controller):
    @http.route("/v2/product", methods=["GET"], auth="none", type="http", csrf=False)
    def product_all(self):
        try:
            products=request.env['product.template'].sudo().search([])
            product_vals=[]
            for product in products:
                product_vals.append({
                    'id'  : product.id,
                    'name': product.name,
                    'list_price': product.list_price

                })
            return request.make_json_response(product_vals,status=200)
        except Exception as error:
            return request.make_json_response({
                'Error':error
            }, status=400)

    @http.route("/v2/product/<int:product_id>", methods=["GET"], auth="none", type="http", csrf=False)
    def product_single(self,product_id):
        try:
            product = request.env['product.template'].sudo().search([('id','=',product_id)])
            if not product:



                return request.make_json_response({
                    'Error': 'no product with this id'
                }, status=400)
            print(product)
            return request.make_json_response({

                    'name': product.name,
                    'list_price': product.list_price},status=200)

        except Exception as error:
            return request.make_json_response({
                'Error': error
            }, status=400)

    @http.route("/product/create",methods=["POST"],auth="none",type="http",csrf=False)
    def product_create(self):
        payload=json.loads(request.httprequest.data.decode())
        # payload=request.jsonrequest
        print(payload)
        product_create=request.env['product.template'].sudo().create({
            'name':payload.get('name'),
            'list_price' : payload.get('price')

        })
        res=[{
            'state':'success',
            'product': product_create.name
        }]
        return request.make_json_response(res,status=201)

    @http.route("/product/update/<int:product_id>", methods=["PUT"], auth="none", type="http", csrf=False)
    def product_update(self,product_id):
        product=request.env['product.template'].sudo().search([('id','=',product_id)])
        payload = json.loads(request.httprequest.data.decode())
        payload_update={}
        if payload.get('name'):
            payload_update['name']=payload.get('name')

        product.write(payload_update)
        res = [{
            'state': 'success',
            'product': product.id
        }]
        return request.make_json_response(res, status=200)

    @http.route("/product/delete/<int:product_id>", methods=["DELETE"], auth="none", type="http", csrf=False)
    def product_delete(self,product_id):
        try:
            product=request.env['product.template'].sudo().search([('id','=',product_id)])
            if not product:
                return request.make_json_response({
                    'Error': 'product not found'
                }, status=400)



            product.unlink()
            res = [{
                'state': 'success',
                'product': product.id
            }]
            return request.make_json_response(res, status=200)

        except Exception as error:
            return request.make_json_response({
                'Error':error
            },status=400)