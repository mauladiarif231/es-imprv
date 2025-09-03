import pandas as pd
import numpy as np
import logging

logger = logging.Logger('catch_all')

def structure_product_elastic(hit):
    data = {}
    source = hit.get('_source')
    data.update({'product_id' : hit.get('_id')})
    data.update({'old_url_key': source.get('old_url_key', '')})
    data.update({'name' : source.get('name')})
    data.update({'url_key' : source.get('url_key')})
    data.update({'company_code': source.get('company_code')})
    data.update({'supplier' : source.get('supplier')})
    data.update({'seo' : source.get('seo')})
    data.update({'tag_search': source.get('tag_search')})
    data.update({'package_content' : source.get('package_content')})
    data.update({'warranty' : source.get('warranty')})
    data.update({'dimension_sap' : source.get('dimension_sap')})
    data.update({'is_stack' : source.get('is_stack')})
    data.update({'packaging_stack_coefficient': source.get('packaging_stack_coefficient')})
    data.update({'single_packaging_weight' : source.get('single_packaging_weight')})
    data.update({'packaging_uom' : source.get('packaging_uom')})
    data.update({'packaging_height' : source.get('packaging_height')})
    data.update({'packaging_length' : source.get('packaging_length')})
    data.update({'packaging_width' : source.get('packaging_width')})
    data.update({'product_length' : source.get('product_length')})
    data.update({'product_width' : source.get('product_width')})
    data.update({'product_height' : source.get('product_height')})
    data.update({'weight' : source.get('weight', 0)})
    data.update({'description' : source.get('description')})
    data.update({'how_to_use' : source.get('how_to_use')})
    data.update({'total_click_item' : source.get('total_click_item')})
    data.update({'most_sales_item' : source.get('most_sales_item')})
    data.update({'default_selling_price' : source.get('default_selling_price')})
    data.update({'default_discount_percentage' : source.get('default_discount_percentage')})
    data.update({'default_sort' : source.get('default_sort')})
    data.update({'inline_script' : source.get('inline_script')})
    data.update({'publish_date' : source.get('publish_date')})
    data.update({'created_at' : source.get('created_at')})
    data.update({'updated_at' : source.get('updated_at')})
    data.update({'extended_at' : source.get('extended_at')})
    data.update({'tips_trick' : source.get('tips_trick')})
    data.update({'is_accessories' : source.get('is_accessories')})
    data.update({'is_in_stock' : source.get('is_in_stock')})
    data.update({'is_sparepart' : source.get('is_sparepart')})
    data.update({'is_ownfleet' : source.get('is_ownfleet', 0)})
    data.update({'default_selling_price_catalog' : source.get('default_selling_price_catalog')})
    data.update({'default_discount_percentage_catalog' : source.get('default_discount_percentage_catalog')})
    data.update({'specification' : source.get('specification')})
    data.update({'related_product' : source.get('related_product')})
    data.update({'shared_commision' : source.get('shared_commision')})
    data.update({'status' : source.get('status')})
    data.update({'brand' : source.get('brand', {})})
    data.update({'attribute_set_id' : source.get('attribute_set_id')})
    data.update({'attribute_variant_set_id' : source.get('attribute_variant_set_id')})
    #data.update({'ownfleet_template_id' : source.get('ownfleet_template_id')})
    data.update({'attributes' : source.get('attributes')})
    data.update({'categories' : source.get('categories')})
    data.update({'categories_AHI' : source.get('categories_AHI')})
    data.update({'categories_HCI' : source.get('categories_HCI')})
    data.update({'categories_TGI' : source.get('categories_TGI')})
    data.update({'variants' : source.get('variants')})
    data.update({'last_modified' : source.get('last_modified')})
    data.update({'is_extended' : source.get('is_extended')})
    data.update({'status_retail' : source.get('status_retail')})
    data.update({'lock_dimension' : source.get('lock_dimension', 0)})
    data.update({'is_apply_multiple' : source.get('is_apply_multiple', None)})
    data.update({'minimum_order' : source.get('minimum_order', None)})
    data.update({'description_mobile' : source.get('description_mobile')})
    data.update({'review' : source.get('review')})
    data.update({'replacement_product' : source.get('replacement_product', '')})
    return data

def structure_variant_null():
    data = {}
    data.update({'sku' : ''})
    data.update({'sku_seller': ''})
    data.update({'priority': 0})
    data.update({'ownfleet_template_id': 0})
    data.update({'is_default': 0})
    data.update({'status_content': ''})
    data.update({'status_buyer': ''})
    data.update({'status_image': ''})
    data.update({'remark_buyer_bu': ''})
    data.update({'remark_content': ''})
    data.update({'label': {}})
    data.update({'v_is_in_stock': {}})
    data.update({'status_mp': ''})
    data.update({'status_buyer_mp': ''})
    data.update({'gtins': {}})
    data.update({'can_gosend': {}})
    data.update({'delivery_method': {}})
    data.update({'can_delivery': 0})
    data.update({'manufacture_no': ''})
    data.update({'attribute_sap': {}})
    data.update({'v_attributes': {}})
    data.update({'follow_default_images': 0})
    data.update({'buyer_remark': ''})
    data.update({'v_created_at': ''})
    data.update({'v_updated_at': ''})
    data.update({'images': {}})
    data.update({'follow_default_videos': 0})
    data.update({'prices': []})
    data.update({'videos': []})
    data.update({'v_status': 0})
    data.update({'is_limited_stock': False})
    data.update({'limited_stock': 0})
    data.update({'v_status_retail': 0})
    data.update({'v_is_ownfleet': 0})
    data.update({'express_courier': []})
    data.update({'lock_express_courier': []})
    data.update({'is_augmented_reality_enabled': False})
    return data

def structure_variant(i,product):
    data = {}
    variants = product.get('variants')
    variant = variants[i]
    data.update({'sku': variant.get('sku')})
    data.update({'sku_seller': str(variant.get('sku_seller')).encode("ascii", "ignore").decode()})
    data.update({'priority': variant.get('priority')})
    data.update({'ownfleet_template_id': variant.get('ownfleet_template_id')})
    data.update({'is_default': variant.get('is_default')})
    data.update({'status_content': variant.get('status_content')})
    data.update({'status_buyer': variant.get('status_buyer')})
    data.update({'status_image': variant.get('status_image')})
    data.update({'remark_buyer_bu': str(variant.get('remark_buyer_bu')).encode("ascii", "ignore").decode()})
    data.update({'remark_content': str(variant.get('remark_content')).encode("ascii", "ignore").decode()})
    data.update({'label': variant.get('label')})
    data.update({'v_is_in_stock': variant.get('is_in_stock')})
    data.update({'status_mp': variant.get('status_mp')})
    data.update({'status_buyer_mp': variant.get('status_buyer_mp')})
    data.update({'gtins': variant.get('gtins')})
    data.update({'can_gosend': variant.get('can_gosend')})
    data.update({'delivery_method': variant.get('delivery_method')})
    data.update({'can_delivery': variant.get('can_delivery')})
    data.update({'manufacture_no': str(variant.get('manufacture_no')).encode("ascii", "ignore").decode()})
    data.update({'attribute_sap': variant.get('attribute_sap')})
    data.update({'v_attributes': variant.get('attributes')})
    data.update({'follow_default_images': variant.get('follow_default_images')})
    data.update({'buyer_remark': variant.get('buyer_remark')})
    data.update({'v_created_at': variant.get('created_at')})
    data.update({'v_updated_at': variant.get('updated_at')})
    data.update({'images': variant.get('images')})
    data.update({'follow_default_videos': variant.get('follow_default_videos')})
    data.update({'prices': variant.get('prices')})
    data.update({'videos': variant.get('videos')})
    data.update({'v_status': variant.get('status')})
    data.update({'is_limited_stock': variant.get('is_limited_stock')})
    data.update({'limited_stock': variant.get('limited_stock')})
    data.update({'v_status_retail': variant.get('status_retail')})
    data.update({'v_is_ownfleet': variant.get('is_ownfleet',0)})
    data.update({'express_courier': variant.get('express_courier')})
    data.update({'lock_express_courier': variant.get('lock_express_courier')})
    data.update({'is_augmented_reality_enabled': variant.get('is_augmented_reality_enabled')})
    data.update({'images_transparent' : variant.get('images_transparent')})
    return data

def get_can_gosend(prod):
    data = []
    if prod.get('can_gosend') is not None:
        for i in prod.get('can_gosend'):
            temp = {}
            temp.update({'sku':prod.get('sku')})
            temp.update({'delivery_method':i.get('delivery_method')})
            data.append(temp)
    return data

def get_delivery_method(prod):
    data = []
    if prod.get('delivery_method') is not None:
        for i in prod.get('delivery_method'):
            temp = {}
            temp.update({'sku':prod.get('sku')})
            temp.update({'delivery_method':i.get('method')})
            data.append(temp)
    return data

def get_product_flat_all(prod):
    data = {}
    data.update({'sku':prod.get('sku')})
    data.update({'sku_seller':str(prod.get('sku_seller')).encode("ascii", "ignore").decode()})
    data.update({'product_id':prod.get('product_id')})
    data.update({'attribute_set_id':prod.get('attribute_set_id', 0)})
    data.update({'attribute_variant_set_id':prod.get('attribute_variant_set_id', 0)})
    data.update({'ownfleet_template_id':prod.get('ownfleet_template_id', 0)})
    data.update({'brand_id':prod.get('brand', {}).get('brand_id', 0)})
    data.update({'supplier_id':prod.get('supplier',{}).get('supplier_id', 0)})
    data.update({'name':str(prod.get('name')).encode("ascii", "ignore").decode()})
    data.update({'name_sap':str(prod.get('attribute_sap', {}).get('name_sap', '')).encode("ascii", "ignore").decode()})
    data.update({'product_group':prod.get('attribute_sap', {}).get('product_group', '')})
    data.update({'product_group_retail':prod.get('attribute_sap', {}).get('product_group_retail', '')})
    data.update({'department_name':prod.get('attribute_sap', {}).get('department_name', '')})
    data.update({'department_bu':prod.get('attribute_sap', {}).get('department_bu', 0)})
    data.update({'block_sisco':prod.get('attribute_sap', {}).get('block_sisco', '')})
    data.update({'department_sisco':prod.get('attribute_sap', {}).get('department_sisco', '')})
    data.update({'department_sisco_desc':prod.get('attribute_sap', {}).get('department_sisco_desc', '')})
    data.update({'description':str(prod.get('description')).encode("ascii", "ignore").decode()})
    data.update({'package_content':prod.get('package_content').encode("ascii", "ignore").decode()})
    data.update({'weight':prod.get('weight', 0)})
    data.update({'manufacture_no':str(prod.get('manufacture_no')).encode("ascii", "ignore").decode()})
    data.update({'specification':str(prod.get('specification')).encode("ascii", "ignore").decode()})
    data.update({'how_to_use':str(prod.get('how_to_use')).encode("ascii", "ignore").decode()})
    data.update({'tips_trick':str(prod.get('tips_trick')).encode("ascii", "ignore").decode()})
    data.update({'product_width':prod.get('product_width')})
    data.update({'product_height':prod.get('product_height')})
    data.update({'product_length':prod.get('product_length')})
    data.update({'packaging_uom':prod.get('packaging_uom')})
    data.update({'packaging_width':prod.get('packaging_width')})
    data.update({'packaging_height':prod.get('packaging_height')})
    data.update({'packaging_length':prod.get('packaging_length')})
    data.update({'case_uom':prod.get('dimension_sap').get('case_uom')})
    data.update({'case_width':prod.get('dimension_sap').get('case_width')})
    data.update({'case_height':prod.get('dimension_sap').get('case_height')})
    data.update({'case_length':prod.get('dimension_sap').get('case_length')})
    data.update({'bom_uom':prod.get('dimension_sap').get('bom_uom')})
    data.update({'bom_width':prod.get('dimension_sap').get('bom_width')})
    data.update({'bom_height':prod.get('dimension_sap').get('bom_height')})
    data.update({'bom_length':prod.get('dimension_sap').get('bom_length')})
    data.update({'bom_volume':prod.get('dimension_sap').get('bom_volume')})
    data.update({'is_bom':prod.get('dimension_sap').get('is_bom')})
    data.update({'variant_is_in_stock_ahi':prod.get('v_is_in_stock', {}).get('AHI', 0)})
    data.update({'variant_is_in_stock_odi':prod.get('v_is_in_stock', {}).get('ODI', 0)})
    data.update({'variant_is_in_stock_hci':prod.get('v_is_in_stock', {}).get('HCI', 0)})
    data.update({'variant_is_in_stock_tgi':prod.get('v_is_in_stock', {}).get('TGI', 0)})
    data.update({'product_is_in_stock_ahi':prod.get('is_in_stock', {}).get('AHI', 0)})
    data.update({'product_is_in_stock_odi':prod.get('is_in_stock', {}).get('ODI', 0)})
    data.update({'product_is_in_stock_tgi':prod.get('is_in_stock', {}).get('HCI', 0)})
    data.update({'product_is_in_stock_tgi':prod.get('is_in_stock', {}).get('TGI', 0)})
    data.update({'label_ahi':prod.get('label').get('AHI')})
    data.update({'label_odi':prod.get('label').get('ODI')})
    data.update({'label_hci':prod.get('label').get('HCI')})
    data.update({'label_tgi':prod.get('label').get('TGI')})
    data.update({'company_code_ahi':prod.get('company_code', {}).get('AHI', 0)})
    data.update({'company_code_odi':prod.get('company_code', {}).get('ODI', 0)})
    data.update({'company_code_hci':prod.get('company_code', {}).get('HCI', 0)})
    data.update({'company_code_tgi':prod.get('company_code', {}).get('TGI', 0)})
    data.update({'default_selling_price':prod.get('default_selling_price')})
    data.update({'default_discount_percentage':prod.get('default_discount_percentage')})
    data.update({'shared_commision':prod.get('shared_commision')})
    data.update({'warranty_services':prod.get('warranty').get('warranty_services')})
    data.update({'warranty_unit':prod.get('warranty').get('warranty_unit')})
    data.update({'warranty_code':prod.get('warranty').get('warranty_code')})
    data.update({'warranty_part':prod.get('warranty').get('warranty_part')})
    data.update({'warranty_contributor':prod.get('warranty').get('warranty_contributor')})
    data.update({'tag_search':str(prod.get('tag_search')).encode("ascii", "ignore").decode()})
    data.update({'meta_description':str(prod.get('seo').get('meta_description')).encode("ascii", "ignore").decode()})
    data.update({'meta_title':str(prod.get('seo').get('meta_title')).encode("ascii", "ignore").decode()})
    data.update({'meta_keyword':str(prod.get('seo').get('meta_keyword')).encode("ascii", "ignore").decode()})
    data.update({'additional_header':prod.get('seo').get('additional_header')})
    data.update({'default_sort':prod.get('default_sort', 0)})
    data.update({'related_product':prod.get('related_product')})
    data.update({'basic_data_text':str(prod.get('attribute_sap', {}).get('basic_data_text','')).encode("ascii", "ignore").decode()})
    data.update({'vendor_source_list':prod.get('attribute_sap', {}).get('vendor_source_list','')})
    data.update({'characteristic':str(prod.get('attribute_sap', {}).get('characteristic','')).encode("ascii", "ignore").decode()})
    data.update({'label':('')})
    data.update({'url_key':prod.get('url_key')})
    data.update({'inline_script':prod.get('inline_script')})
    data.update({'remark_buyer_bu':str(prod.get('remark_buyer_bu')).encode("ascii", "ignore").decode()})
    data.update({'remark_content':str(prod.get('remark_content')).encode("ascii", "ignore").decode()})
    data.update({'status_content':prod.get('status_content')})
    data.update({'status_mp':prod.get('status_mp')})
    data.update({'status_buyer_mp':prod.get('status_buyer_mp')})
    data.update({'status_buyer':prod.get('status_buyer')})
    data.update({'status_image':prod.get('status_image')})
    data.update({'follow_default_images':prod.get('follow_default_images', 0)})
    data.update({'follow_default_videos':prod.get('follow_default_videos', 0)})
    data.update({'variant_created_at':prod.get('v_created_at')})
    data.update({'variant_updated_at':prod.get('v_updated_at')})
    data.update({'product_created_at':prod.get('created_at')})
    data.update({'product_updated_at':prod.get('updated_at')})
    data.update({'product_publish_date':prod.get('publish_date')})
    data.update({'variant_status':prod.get('v_status', 0)})
    data.update({'product_status':prod.get('status', 0)})
    data.update({'priority':prod.get('priority', 0)})
    data.update({'is_default':prod.get('is_default', 0)})
    data.update({'is_accessories':prod.get('is_accessories', 0)})
    data.update({'is_sparepart':prod.get('is_sparepart', 0)})
    data.update({'is_extended':prod.get('is_extended', 0)})
    data.update({'product_status_retail':prod.get('status_retail', 0)})
    data.update({'variant_status_retail':prod.get('v_status_retail', 0)})
    data.update({'supply_source':prod.get('attribute_sap', {}).get('new_retail',{}).get('supply_source', '')})
    data.update({'consignment_control':prod.get('attribute_sap', {}).get('new_retail', {}).get('consignment_control', '')})
    data.update({'purchasing_org':prod.get('attribute_sap', {}).get('new_retail', {}).get('purchasing_org', '')})
    data.update({'ah_sisco':prod.get('attribute_sap', {}).get('ah_sisco')})
    data.update({'lock_dimension':prod.get('lock_dimension', 0)})
    data.update({'description_mobile':str(prod.get('description_mobile')).encode("ascii", "ignore").decode()})
    data.update({'replacement_product':prod.get('replacement_product','')})
    data.update({'product_extended_at':prod.get('extended_at')})
    return [data]

def get_product_flat(prod):
    data = {}
    data.update({'sku':prod.get('sku')})
    data.update({'sku_seller':str(prod.get('sku_seller')).encode("ascii", "ignore").decode()})
    data.update({'product_id':prod.get('product_id')})
    data.update({'attribute_set_id':prod.get('attribute_set_id', 0)})
    data.update({'attribute_variant_set_id':prod.get('attribute_variant_set_id', 0)})
    data.update({'ownfleet_template_id':prod.get('ownfleet_template_id', 0)})
    data.update({'brand_id':prod.get('brand').get('brand_id', 0)})
    data.update({'supplier_id':prod.get('supplier').get('supplier_id', 0)})
    data.update({'name':str(prod.get('name')).encode("ascii", "ignore").decode()})
    data.update({'name_sap':str(prod.get('attribute_sap', {}).get('name_sap', '')).encode("ascii", "ignore").decode()})
    data.update({'product_group':prod.get('attribute_sap').get('product_group', '')})
    data.update({'product_group_retail':prod.get('attribute_sap', {}).get('product_group_retail', '')})
    data.update({'department_name':prod.get('attribute_sap', {}).get('department_name', '')})
    data.update({'department_bu':prod.get('attribute_sap', {}).get('department_bu', 0)})
    data.update({'block_sisco':prod.get('attribute_sap', {}).get('block_sisco', '')})
    data.update({'department_sisco':prod.get('attribute_sap', {}).get('department_sisco', '')})
    data.update({'department_sisco_desc':prod.get('attribute_sap', {}).get('department_sisco_desc', '')})
    data.update({'description':str(prod.get('description')).encode("ascii", "ignore").decode()})
    data.update({'package_content':str(prod.get('package_content')).encode("ascii", "ignore").decode()})
    data.update({'weight':prod.get('weight',0)})
    data.update({'manufacture_no':str(prod.get('manufacture_no')).encode("ascii", "ignore").decode()})
    data.update({'specification':str(prod.get('specification')).encode("ascii", "ignore").decode()})
    data.update({'how_to_use':str(prod.get('how_to_use')).encode("ascii", "ignore").decode()})
    data.update({'tips_trick':str(prod.get('tips_trick')).encode("ascii", "ignore").decode()})
    data.update({'product_width':prod.get('product_width')})
    data.update({'product_height':prod.get('product_height')})
    data.update({'product_length':prod.get('product_length')})
    data.update({'packaging_uom':prod.get('packaging_uom')})
    data.update({'packaging_width':prod.get('packaging_width')})
    data.update({'packaging_height':prod.get('packaging_height')})
    data.update({'packaging_length':prod.get('packaging_length')})
    data.update({'case_uom':prod.get('dimension_sap').get('case_uom')})
    data.update({'case_width':prod.get('dimension_sap').get('case_width')})
    data.update({'case_height':prod.get('dimension_sap').get('case_height')})
    data.update({'case_length':prod.get('dimension_sap').get('case_length')})
    data.update({'bom_uom':prod.get('dimension_sap').get('bom_uom')})
    data.update({'bom_width':prod.get('dimension_sap').get('bom_width')})
    data.update({'bom_height':prod.get('dimension_sap').get('bom_height')})
    data.update({'bom_length':prod.get('dimension_sap').get('bom_length')})
    data.update({'bom_volume':prod.get('dimension_sap').get('bom_volume')})
    data.update({'is_bom':prod.get('dimension_sap').get('is_bom')})
    data.update({'is_stack':prod.get('is_stack', 0)})
    data.update({'packaging_stack_coefficient':prod.get('packaging_stack_coefficient')})
    data.update({'single_packaging_weight':prod.get('single_packaging_weight')})
    data.update({'variant_is_in_stock_ahi':prod.get('v_is_in_stock', {}).get('AHI', 0)})
    data.update({'variant_is_in_stock_odi':prod.get('v_is_in_stock', {}).get('ODI', 0)})
    data.update({'variant_is_in_stock_hci':prod.get('v_is_in_stock', {}).get('HCI', 0)})
    data.update({'variant_is_in_stock_tgi':prod.get('v_is_in_stock', {}).get('TGI', 0)})
    data.update({'product_is_in_stock_ahi':prod.get('is_in_stock', {}).get('AHI', 0)})
    data.update({'product_is_in_stock_odi':prod.get('is_in_stock', {}).get('ODI', 0)})
    data.update({'product_is_in_stock_tgi':prod.get('is_in_stock', {}).get('HCI', 0)})
    data.update({'product_is_in_stock_tgi':prod.get('is_in_stock', {}).get('TGI', 0)})
    data.update({'label_ahi':prod.get('label').get('AHI')})
    data.update({'label_odi':prod.get('label').get('ODI')})
    data.update({'label_hci':prod.get('label').get('HCI')})
    data.update({'label_tgi':prod.get('label').get('TGI')})
    data.update({'company_code_ahi':prod.get('company_code', {}).get('AHI', 0)})
    data.update({'company_code_odi':prod.get('company_code', {}).get('ODI', 0)})
    data.update({'company_code_hci':prod.get('company_code', {}).get('HCI', 0)})
    data.update({'company_code_tgi':prod.get('company_code', {}).get('TGI', 0)})
    data.update({'default_selling_price':prod.get('default_selling_price')})
    data.update({'default_discount_percentage':prod.get('default_discount_percentage')})
    data.update({'shared_commision':prod.get('shared_commision')})
    data.update({'warranty_services':prod.get('warranty').get('warranty_services')})
    data.update({'warranty_unit':prod.get('warranty').get('warranty_unit')})
    data.update({'warranty_code':prod.get('warranty').get('warranty_code')})
    data.update({'warranty_part':prod.get('warranty').get('warranty_part')})
    data.update({'warranty_contributor':prod.get('warranty').get('warranty_contributor')})
    data.update({'tag_search':str(prod.get('tag_search')).encode("ascii", "ignore").decode()})
    data.update({'meta_description':str(prod.get('seo').get('meta_description')).encode("ascii", "ignore").decode()})
    data.update({'meta_title':str(prod.get('seo').get('meta_title')).encode("ascii", "ignore").decode()})
    data.update({'meta_keyword':str(prod.get('seo').get('meta_keyword')).encode("ascii", "ignore").decode()})
    data.update({'additional_header':prod.get('seo').get('additional_header')})
    data.update({'default_sort':prod.get('default_sort', 0)})
    data.update({'related_product':prod.get('related_product')})
    data.update({'basic_data_text':str(prod.get('attribute_sap', {}).get('basic_data_text', '')).encode("ascii", "ignore").decode()})
    data.update({'vendor_source_list':prod.get('attribute_sap', {}).get('vendor_source_list', '')})
    data.update({'characteristic':str(prod.get('attribute_sap', {}).get('characteristic', '')).encode("ascii", "ignore").decode()})
    data.update({'label':('')})
    data.update({'url_key':prod.get('url_key')})
    data.update({'inline_script':prod.get('inline_script')})
    data.update({'remark_buyer_bu':str(prod.get('remark_buyer_bu')).encode("ascii", "ignore").decode()})
    data.update({'remark_content':str(prod.get('remark_content')).encode("ascii", "ignore").decode()})
    data.update({'status_content':prod.get('status_content')})
    data.update({'status_mp':prod.get('status_mp')})
    data.update({'status_buyer_mp':prod.get('status_buyer_mp')})
    data.update({'status_buyer':prod.get('status_buyer')})
    data.update({'status_image':prod.get('status_image')})
    data.update({'follow_default_images':prod.get('follow_default_images', 0)})
    data.update({'follow_default_videos':prod.get('follow_default_videos', 0)})
    data.update({'variant_created_at':prod.get('v_created_at')})
    data.update({'variant_updated_at':prod.get('v_updated_at')})
    data.update({'product_created_at':prod.get('created_at')})
    data.update({'product_updated_at':prod.get('updated_at')})
    data.update({'product_publish_date':prod.get('publish_date')})
    data.update({'variant_status':prod.get('v_status', 0)})
    data.update({'product_status':prod.get('status', 0)})
    data.update({'priority':prod.get('priority', 0)})
    data.update({'is_default':prod.get('is_default', 0)})
    data.update({'is_accessories':prod.get('is_accessories', 0)})
    data.update({'is_sparepart':prod.get('is_sparepart', 0)})
    data.update({'is_extended':prod.get('is_extended', 0)})
    data.update({'product_status_retail':prod.get('status_retail', 0)})
    data.update({'variant_status_retail':prod.get('v_status_retail')})
    data.update({'supply_source':prod.get('attribute_sap', {}).get('new_retail',{}).get('supply_source', '')})
    data.update({'consignment_control':prod.get('attribute_sap', {}).get('new_retail', {}).get('consignment_control', '')})
    data.update({'purchasing_org':prod.get('attribute_sap', {}).get('new_retail', {}).get('purchasing_org', '')})
    data.update({'ah_sisco':prod.get('attribute_sap', {}).get('ah_sisco', '')})
    data.update({'lock_dimension':prod.get('lock_dimension', 0)})
    data.update({'buyer_remark':prod.get('buyer_remark')})
    data.update({'description_mobile':str(prod.get('description_mobile')).encode("ascii", "ignore").decode()})
    data.update({'replacement_product':prod.get('replacement_product','')})
    data.update({'product_extended_at':prod.get('extended_at')})
    return [data]

def get_product_flat_extra_info(prod):
    data = {}
    data.update({'sku':prod.get('sku')})
    data.update({'product_id':prod.get('product_id')})
    data.update({'is_limited_stock':prod.get('is_limited_stock', False)})
    data.update({'limited_stock':prod.get('limited_stock', 0)})
    data.update({'is_augmented_reality_enabled':prod.get('is_augmented_reality_enabled', False)})
    data.update({'is_apply_multiple':prod.get('is_apply_multiple', None)})
    data.update({'minimum_order':prod.get('minimum_order', None)})
    data.update({'review_score_odi':prod.get('review', {}).get("ODI", {}).get('score',None)})
    data.update({'review_total_odi':prod.get('review', {}).get("ODI", {}).get('total',None)})
    data.update({'review_last_updated_odi':prod.get('review', {}).get("ODI", {}).get('last_updated',None)})
    data.update({'review_rating_odi':prod.get('review', {}).get("ODI", {}).get('rating',None)})
    data.update({'review_rating_sum_odi':prod.get('review', {}).get("ODI", {}).get('rating_sum',None)})
    return [data]

def get_product_flat_2_attribute_variant(prod):
    list_data = []
    if prod.get('v_attributes') is not None:
        for i in prod.get('v_attributes'):
            data = {}
            data.update({'sku':prod.get('sku')})
            data.update({'attribute_id':i.get('attribute_id', 0)})
            data.update({'attribute_name':i.get('attribute_name')})
            data.update({'attribute_label':i.get('attribute_label')})
            data.update({'attribute_value':i.get('attribute_value')})
            if (isinstance(i.get('attribute_option'),dict)):
                data.update({'option_id':i.get('attribute_option').get('option_id', 0)})
                data.update({'option_value':i.get('attribute_option').get('option_value',0)})
                data.update({'extra_information':i.get('attribute_option').get('extra_information')})
            else:
                data.update({'option_id':0})
                data.update({'option_value':0})
                data.update({'extra_information':''})
            data.update({'is_filtering':i.get('is_filtering', 0)})
            data.update({'is_visible_on_frontend':i.get('is_visible_on_frontend', 0)})
            list_data.append(data)
    return list_data

def get_gtins(prod):
    list_data = []
    if prod.get('gtins') is not None:
        for i in prod.get('gtins'):
            data = {}
            data.update({'sku': prod.get('sku')})
            data.update({'gtin': i.get('gtin')})
            list_data.append(data)
    return list_data

def get_images(prod):
    list_data = []
    if prod.get('images') is not None:
        for i in prod.get('images'):
            data = {}
            data.update({'sku':prod.get('sku')})
            data.update({'image_url':i.get('image_url')})
            data.update({'image_beta_url':i.get('image_beta_url')})
            data.update({'angle':i.get('angle', 0)})
            data.update({'status':i.get('status', 0)})
            list_data.append(data)
    return list_data

def get_videos(prod):
    list_data = []
    if prod.get('videos') is not None:
        for i in prod.get('videos'):
            data = {}
            data.update({'sku':prod.get('sku')})
            data.update({'video_url':i.get('video_url')})
            data.update({'video_beta_url':''})
            data.update({'priority':i.get('priority', 0)})
            data.update({'status':i.get('status', 0)})
            list_data.append(data)
    return list_data

def get_express_courier(prod):
    list_data = []
    if prod.get('express_courier') is not None:
        for i in prod.get('express_courier'):
            data = {}
            data.update({'sku':prod.get('sku')})
            data.update({'carrier_id':i.get('carrier_id', 0)})
            list_data.append(data)
    return list_data

def get_lock_express_courier(prod):
    list_data = []
    if prod.get('lock_express_courier') is not None:
        for i in prod.get('lock_express_courier'):
            data = {}
            data.update({'sku':prod.get('sku')})
            data.update({'carrier_id': i.get('carrier_id', 0)})
            list_data.append(data)
    return list_data

def get_product_flat_2_attribute(prod):
    list_data = []
    if prod.get('attributes') is not None:
        for i in prod.get('attributes'):
            data = {}
            data.update({'product_id':prod.get('product_id')})
            data.update({'attribute_id':i.get('attribute_id')})
            #flag attribute_option
            if (isinstance(i.get('attribute_option'),dict)):
                data.update({'option_id': i.get('attribute_option', {}).get('option_id', 0)})
            else:
                data.update({'option_id': 0})
            #flag attribute unit option
            if (isinstance(i.get('attribute_unit_option'),dict)):
                data.update({'unit_option_id': i.get('attribute_unit_option', {}).get('unit_option_id', 0)})
            else:
                data.update({'unit_option_id': 0})
            data.update({'attribute_name':i.get('attribute_name')})
            data.update({'attribute_type':i.get('attribute_type')})
            data.update({'attribute_label':i.get('attribute_label')})
            data.update({'attribute_value':i.get('attribute_value')})
            data.update({'attribute_unit_value':i.get('attribute_unit_value')})
            #flag attribute_option
            if (isinstance(i.get('attribute_option'),dict)):
                data.update({'option_value': i.get('attribute_option',{}).get('option_value', 0)})
            else:
                data.update({'option_value': 0})
            #flag attribute unit option
            if (isinstance(i.get('attribute_unit_option'),dict)):
                data.update({'unit_option_value': i.get('attribute_unit_option', {}).get('unit_option_value', 0)})
            else:
                data.update({'unit_option_value': 0})
            data.update({'is_filtering':i.get('is_filtering', 0)})
            data.update({'is_visible_on_frontend':i.get('is_visible_on_frontend', 0)})
            list_data.append(data)
    return list_data

def get_categories(prod):
    list_data = []
    if prod.get('categories') is not None:
        for i in prod.get('categories'):
            data = {}
            data.update({'product_id':prod.get('product_id')})
            data.update({'category_id':i.get('category_id', 0)})
            data.update({'breadcrumb_position':i.get('breadcrumb_position', 0)})
            data.update({'name' : str(i.get('name')).encode("ascii", "ignore").decode()})
            data.update({'priority' : i.get('priority',0)})
            data.update({'url_key':i.get('url_key')})
            list_data.append(data)
    return list_data

def get_categories_ahi(prod):
    list_data = []
    if prod.get('categories_AHI') is not None:
        for i in prod.get('categories_AHI'):
            data = {}
            data.update({'product_id':prod.get('product_id')})
            data.update({'category_id':i.get('category_id', 0)})
            data.update({'breadcrumb_position':i.get('breadcrumb_position', 0)})
            data.update({'name' : str(i.get('name')).encode("ascii", "ignore").decode()})
            data.update({'priority' : i.get('priority',0)})
            data.update({'url_key':i.get('url_key')})
            list_data.append(data)
    return list_data

def get_categories_hci(prod):
    list_data = []
    if prod.get('categories_HCI') is not None:
        for i in prod.get('categories_HCI'):
            data = {}
            data.update({'product_id':prod.get('product_id')})
            data.update({'category_id':i.get('category_id', 0)})
            data.update({'breadcrumb_position':i.get('breadcrumb_position', 0)})
            data.update({'name' : str(i.get('name')).encode("ascii", "ignore").decode()})
            data.update({'priority' : i.get('priority',0)})
            data.update({'url_key':i.get('url_key')})
            list_data.append(data)
    return list_data

#flag
def get_categories_tgi(prod):
    list_data = []
    if prod.get('categories_TGI') is not None:
        for i in prod.get('categories_TGI'):
            data = {}
            data.update({'product_id':prod.get('product_id')})
            data.update({'category_id':i.get('category_id', 0)})
            data.update({'breadcrumb_position':i.get('breadcrumb_position', 0)})
            data.update({'name' : str(i.get('name')).encode("ascii", "ignore").decode()})
            data.update({'priority' : i.get('priority',0)})
            data.update({'url_key':i.get('url_key')})
            list_data.append(data)
    return list_data


def get_images_transparant(prod):
    list_data = []
    if prod.get('images_transparent') is not None:
        for i in prod.get('images_transparent'):
            data = {}
            data.update({'sku':prod.get('sku')})
            data.update({'image_url':i.get('image_url')})
            data.update({'image_beta_url':i.get('image_beta_url')})
            data.update({'angle':i.get('angle', 0)})
            data.update({'status':i.get('status', 0)})
            list_data.append(data)
    return list_data

def get_all_data(hit):
    print('Starting mapping data ..')
    can_gosend = []
    delivery_method = []
    product_flat_all = []
    product_flat_extra_info = []
    product_flat = []
    product_flat_2_attribute_variant = []
    gtins_variant = []
    images = []
    videos = []
    express_courier = []
    lock_express_courier = []
    product_flat_2_attribute = []
    categories = []
    categories_ahi = []
    categories_hci = []
    categories_tgi = []
    images_transparant = []
    for i in range(len(hit)):
        try:
            prod = structure_product_elastic(hit[i])
            if prod.get('variants') is None or prod.get('variants') == []:
                prod.update(structure_variant_null())
                # Data can_gosend
                can_gosend.extend(get_can_gosend(prod))
                # Data delivery_method
                delivery_method.extend(get_delivery_method(prod))
                # Data product_flat_all
                product_flat_all.extend(get_product_flat_all(prod))
                # Data Extran info product
                product_flat_extra_info.extend(get_product_flat_extra_info(prod))
                # Data product_flat
                if prod.get('is_extended') == 10:
                    product_flat.extend(get_product_flat(prod))
                # Data product_flat_2_attribute_variant
                product_flat_2_attribute_variant.extend(get_product_flat_2_attribute_variant(prod))
                # Data gtins_variant
                gtins_variant.extend(get_gtins(prod))
                # Data Images
                images.extend(get_images(prod))
                # Data videos
                videos.extend(get_videos(prod))
                # Data Express_courrier
                express_courier.extend(get_express_courier(prod))
                # Data Lock Express Courier
                lock_express_courier.extend(get_lock_express_courier(prod))
                # Data product_flat_2_attribute_variant
                product_flat_2_attribute.extend(get_product_flat_2_attribute(prod))
                # Data categories
                categories.extend(get_categories(prod))
                # Data categories_ahi
                categories_ahi.extend(get_categories_ahi(prod))
                # Data categories_hci
                categories_hci.extend(get_categories_hci(prod))
                # Data categories_tgi flag
                categories_tgi.extend(get_categories_tgi(prod))
                # Data categories_tgi flag
                images_transparant.extend(get_images_transparant(prod))
            else:
                for variant in range(len(prod.get('variants'))):
                    prod.update(structure_variant(variant,prod))
                    # Data can_gosend
                    can_gosend.extend(get_can_gosend(prod))
                    # Data delivery_method
                    delivery_method.extend(get_delivery_method(prod))
                    # Data product_flat_all
                    product_flat_all.extend(get_product_flat_all(prod))
                    # Data Extran info product
                    product_flat_extra_info.extend(get_product_flat_extra_info(prod))
                    # Data product_flat
                    if prod.get('is_extended') == 10:
                        product_flat.extend(get_product_flat(prod))
                    # Data product_flat_2_attribute_variant
                    product_flat_2_attribute_variant.extend(get_product_flat_2_attribute_variant(prod))
                    # Data gtins_variant
                    gtins_variant.extend(get_gtins(prod))
                    # Data Images
                    images.extend(get_images(prod))
                    # Data videos
                    videos.extend(get_videos(prod))
                    # Data Express_courrier
                    express_courier.extend(get_express_courier(prod))
                    # Data Lock Express Courier
                    lock_express_courier.extend(get_lock_express_courier(prod))
                    # Data product_flat_2_attribute_variant
                    product_flat_2_attribute.extend(get_product_flat_2_attribute(prod))
                    # Data categories
                    categories.extend(get_categories(prod))
                    # Data categories_ahi
                    categories_ahi.extend(get_categories_ahi(prod))
                    # Data categories_hci
                    categories_hci.extend(get_categories_hci(prod))
                    # Data categories_tgi flag
                    categories_tgi.extend(get_categories_tgi(prod))
                    # Data categories_tgi flag
                    images_transparant.extend(get_images_transparant(prod))
        except BaseException as e:
            logger.error('Failed to do something: '+ str(e))
            print('Skipping id '+str(prod.get('product_id')))
            continue
    return [can_gosend,delivery_method,product_flat_all,product_flat,product_flat_2_attribute_variant,gtins_variant,images,videos,express_courier,lock_express_courier,product_flat_2_attribute,categories,categories_ahi,categories_hci,categories_tgi, product_flat_extra_info, images_transparant]

note = "need to encode character : {'how_to_use', 'package_content', 'manufacture_no', 'characteristic', 'remark_content', 'sku_seller', 'basic_data_text', 'name_sap', 'description', 'specification', 'remark_buyer_bu', 'tag_search', 'meta_title', 'meta_keyword', 'tips_trick', 'meta_description', 'name'}"
