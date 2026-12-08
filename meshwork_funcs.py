"""مولّد تلقائياً — مكتبة meshwork لـ APL.

مكتبة meshwork للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meshwork، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MESHWORK_FUNCS = {
    "ميشورك_اوتوماتيون_ادابتيرس_ريست_ادابتير": "meshwork.automation.adapters.RestAdapter",
    "ميشورك_اوتوماتيون_ادابتيرس_ريست_ادابتير_بوست": "meshwork.automation.adapters.RestAdapter.post",
    "ميشورك_اوتوماتيون_ادابتيرس_ريست_ادابتير_بوست_ملف": "meshwork.automation.adapters.RestAdapter.post_file",
    "ميشورك_اوتوماتيون_ادابتيرس_ريست_ادابتير_جلب": "meshwork.automation.adapters.RestAdapter.get",
    "ميشورك_اوتوماتيون_ادابتيرس_ناتس_ادابتير": "meshwork.automation.adapters.NatsAdapter",
    "ميشورك_اوتوماتيون_ادابتيرس_ناتس_ادابتير_بوست": "meshwork.automation.adapters.NatsAdapter.post",
    "ميشورك_اوتوماتيون_ادابتيرس_ناتس_ادابتير_بوست_إلى": "meshwork.automation.adapters.NatsAdapter.post_to",
    "ميشورك_اوتوماتيون_ادابتيرس_ناتس_ادابتير_ليستين": "meshwork.automation.adapters.NatsAdapter.listen",
    "ميشورك_اوتوماتيون_ادابتيرس_ناتس_ادابتير_ليستين_اس": "meshwork.automation.adapters.NatsAdapter.listen_as",
    "ميشورك_اوتوماتيون_ادابتيرس_ناتس_ادابتير_ونليستين": "meshwork.automation.adapters.NatsAdapter.unlisten",
    "ميشورك_اوتوماتيون_موديلس_اوتوماتيون_ريكويست": "meshwork.automation.models.AutomationRequest",
    "ميشورك_اوتوماتيون_موديلس_اوتوماتيون_ريكويست_نتيجة": "meshwork.automation.models.AutomationRequestResult",
    "ميشورك_اوتوماتيون_موديلس_اوتوماتيون_موديل": "meshwork.automation.models.AutomationModel",
    "ميشورك_اوتوماتيون_موديلس_اوتوماتيونس_ريسبونس": "meshwork.automation.models.AutomationsResponse",
    "ميشورك_اوتوماتيون_موديلس_بولك_اوتوماتيون_ريكويست": "meshwork.automation.models.BulkAutomationRequest",
    "ميشورك_اوتوماتيون_موديلس_كروب_يماج_ريكويست": "meshwork.automation.models.CropImageRequest",
    "ميشورك_اوتوماتيون_موديلس_يفينت_اوتوماتيون_ريسبونس": "meshwork.automation.models.EventAutomationResponse",
    "ميشورك_اوتوماتيون_وتيلس_خطأ_هاندلير": "meshwork.automation.utils.error_handler",
    "ميشورك_اوتوماتيون_وتيلس_فورمات_استثناء": "meshwork.automation.utils.format_exception",
    "ميشورك_اوتوماتيون_وتيلس_ناتس_سوبميت": "meshwork.automation.utils.nats_submit",
    "ميشورك_اوتوماتيون_وركفلو_بارس": "meshwork.automation.workflow.parse",
    "ميشورك_اوتوماتيون_وركفلو_نود": "meshwork.automation.workflow.Node",
    "ميشورك_اوتوماتيون_وركفلو_وركفلو": "meshwork.automation.workflow.Workflow",
    "ميشورك_اوتوماتيون_وركفلو_وركفلو_جزء": "meshwork.automation.workflow.WorkflowPart",
    "ميشورك_اوتوماتيون_وركفلو_وركفلو_جلب_بدء_نوديس": "meshwork.automation.workflow.Workflow.get_start_nodes",
    "ميشورك_اوتوماتيون_وركفلو_وركفلو_جلب_نهاية_نوديس": "meshwork.automation.workflow.Workflow.get_end_nodes",
    "ميشورك_اوتوماتيون_وركفلو_يدج": "meshwork.automation.workflow.Edge",
    "ميشورك_اوث_اوثوريزاتيون_تشيك_اسيت_فيرسيون_رول": "meshwork.auth.authorization.check_asset_version_role",
    "ميشورك_اوث_اوثوريزاتيون_تشيك_جوب_ديف_رول": "meshwork.auth.authorization.check_job_def_role",
    "ميشورك_اوث_اوثوريزاتيون_رول_خطأ": "meshwork.auth.authorization.RoleError",
    "ميشورك_اوث_اوثوريزاتيون_سكوب": "meshwork.auth.authorization.Scope",
    "ميشورك_اوث_اوثوريزاتيون_فاليدات_روليس": "meshwork.auth.authorization.validate_roles",
    "ميشورك_رونتيم_بارامس_بارام_خطأ": "meshwork.runtime.params.ParamError",
    "ميشورك_رونتيم_بارامس_بوبولات_كونستانتس": "meshwork.runtime.params.populate_constants",
    "ميشورك_رونتيم_بارامس_دونلود_ملف": "meshwork.runtime.params.download_file",
    "ميشورك_رونتيم_بارامس_ريبير_باراميتيرس": "meshwork.runtime.params.repair_parameters",
    "ميشورك_رونتيم_بارامس_ريسولف_بارامس": "meshwork.runtime.params.resolve_params",
    "ميشورك_رونتيم_بارامس_فاليدات_بارام": "meshwork.runtime.params.validate_param",
    "ميشورك_رونتيم_بارامس_فاليدات_بارامس": "meshwork.runtime.params.validate_params",
    "ميشورك_رونتيم_بارامس_كاست_نوميريك_أنواع": "meshwork.runtime.params.cast_numeric_types",
    "ميشورك_رونتيم_ديكوراتورس_بروباجات_تيليميتري_كونتيكست": "meshwork.runtime.decorators.propagate_telemetry_context",
    "ميشورك_رونتيم_ديكوراتورس_سجل_سقل_كويريس": "meshwork.runtime.decorators.log_sql_queries",
    "ميشورك_ساورسيس_ميموري_إنشاء_ميموري_ساورك": "meshwork.sources.memory.create_memory_source",
    "ميشورك_ساورك_أنواع_أضف_ساورك_نوع": "meshwork.source_types.add_source_type",
    "ميشورك_ساورك_أنواع_إنشاء_ساورك": "meshwork.source_types.create_source",
    "ميشورك_ساورك_أنواع_احذف_ساورك_نوع": "meshwork.source_types.remove_source_type",
    "ميشورك_فونكس_باونداري": "meshwork.funcs.Boundary",
    "ميشورك_كلينت_وبس_اقرأ_كلينت_وب": "meshwork.client_ops.ReadClientOp",
    "ميشورك_كلينت_وبس_كلينت_وب": "meshwork.client_ops.ClientOp",
    "ميشورك_كومبيل_ربسك_بارس_فهرس_مينو_باراميتير": "meshwork.compile.rpsc.parse_index_menu_parameter",
    "ميشورك_كومبيل_ربسك_بارس_نص_مينو_باراميتير": "meshwork.compile.rpsc.parse_string_menu_parameter",
    "ميشورك_كومبيل_ربسك_كومبيل_ينتيرفاك": "meshwork.compile.rpsc.compile_interface",
    "ميشورك_موديلس_اسيتس_اسيت_فيرسيون_ريف": "meshwork.models.assets.AssetVersionRef",
    "ميشورك_موديلس_اسيتس_اسيت_فيرسيون_ريف_إنشاء": "meshwork.models.assets.AssetVersionRef.create",
    "ميشورك_موديلس_اسيتس_اسيت_فيرسيون_ينتري_بوينت_ريفيرينك": "meshwork.models.assets.AssetVersionEntryPointReference",
    "ميشورك_موديلس_بارامس_باراميتير_سبيك": "meshwork.models.params.ParameterSpec",
    "ميشورك_موديلس_بارامس_باراميتير_سبيك_موديل": "meshwork.models.params.ParameterSpecModel",
    "ميشورك_موديلس_بارامس_باراميتير_ضبط": "meshwork.models.params.ParameterSet",
    "ميشورك_موديلس_بارامس_باراميتير_ضبط_تشيك_باراميتير_أنواع": "meshwork.models.params.ParameterSet.check_parameter_types",
    "ميشورك_موديلس_بارامس_باراميتير_ضبط_جلب_باراميتير_سبيكس": "meshwork.models.params.ParameterSet.get_parameter_specs",
    "ميشورك_موديلس_بارامس_بارم_تيمبلات_سبيك": "meshwork.models.params.ParmTemplateSpec",
    "ميشورك_موديلس_بارامس_بوتون_بارم_تيمبلات_سبيك": "meshwork.models.params.ButtonParmTemplateSpec",
    "ميشورك_موديلس_بارامس_بيانات_بارم_تيمبلات_سبيك": "meshwork.models.params.DataParmTemplateSpec",
    "ميشورك_موديلس_بارامس_توجل_بارم_تيمبلات_سبيك": "meshwork.models.params.ToggleParmTemplateSpec",
    "ميشورك_موديلس_بارامس_رامب_باراميتير_سبيك": "meshwork.models.params.RampParameterSpec",
    "ميشورك_موديلس_بارامس_رامب_بارم_تيمبلات_سبيك": "meshwork.models.params.RampParmTemplateSpec",
    "ميشورك_موديلس_بارامس_رامب_بوينت_سبيك": "meshwork.models.params.RampPointSpec",
    "ميشورك_موديلس_بارامس_رامب_قيمة_بوينت_سبيك": "meshwork.models.params.RampValuePointSpec",
    "ميشورك_موديلس_بارامس_رامب_كولور_بوينت_سبيك": "meshwork.models.params.RampColorPointSpec",
    "ميشورك_موديلس_بارامس_سيباراتور_بارم_تيمبلات_سبيك": "meshwork.models.params.SeparatorParmTemplateSpec",
    "ميشورك_موديلس_بارامس_صحيح_باراميتير_سبيك": "meshwork.models.params.IntParameterSpec",
    "ميشورك_موديلس_بارامس_صحيح_بارم_تيمبلات_سبيك": "meshwork.models.params.IntParmTemplateSpec",
    "ميشورك_موديلس_بارامس_عشري_باراميتير_سبيك": "meshwork.models.params.FloatParameterSpec",
    "ميشورك_موديلس_بارامس_عشري_بارم_تيمبلات_سبيك": "meshwork.models.params.FloatParmTemplateSpec",
    "ميشورك_موديلس_بارامس_فولدير_بارم_تيمبلات_سبيك": "meshwork.models.params.FolderParmTemplateSpec",
    "ميشورك_موديلس_بارامس_فولدير_ضبط_بارم_تيمبلات_سبيك": "meshwork.models.params.FolderSetParmTemplateSpec",
    "ميشورك_موديلس_بارامس_لابيل_بارم_تيمبلات_سبيك": "meshwork.models.params.LabelParmTemplateSpec",
    "ميشورك_موديلس_بارامس_ملف_باراميتير": "meshwork.models.params.FileParameter",
    "ميشورك_موديلس_بارامس_ملف_باراميتير_سبيك": "meshwork.models.params.FileParameterSpec",
    "ميشورك_موديلس_بارامس_منطقي_باراميتير_سبيك": "meshwork.models.params.BoolParameterSpec",
    "ميشورك_موديلس_بارامس_مينو_بارم_تيمبلات_سبيك": "meshwork.models.params.MenuParmTemplateSpec",
    "ميشورك_موديلس_بارامس_نص_باراميتير_سبيك": "meshwork.models.params.StringParameterSpec",
    "ميشورك_موديلس_بارامس_نص_بارم_تيمبلات_سبيك": "meshwork.models.params.StringParmTemplateSpec",
    "ميشورك_موديلس_بارامس_ينوم_باراميتير_سبيك": "meshwork.models.params.EnumParameterSpec",
    "ميشورك_موديلس_بارامس_ينوم_قيمة_سبيك": "meshwork.models.params.EnumValueSpec",
    "ميشورك_موديلس_ستريمينج_اوتبوت_فيليس": "meshwork.models.streaming.OutputFiles",
    "ميشورك_موديلس_ستريمينج_بروجريس": "meshwork.models.streaming.Progress",
    "ميشورك_موديلس_ستريمينج_بروسيس_تدفق_عنصر": "meshwork.models.streaming.ProcessStreamItem",
    "ميشورك_موديلس_ستريمينج_تدفق_عنصر": "meshwork.models.streaming.StreamItem",
    "ميشورك_موديلس_ستريمينج_جوب_ديفينيتيون": "meshwork.models.streaming.JobDefinition",
    "ميشورك_موديلس_ستريمينج_خطأ": "meshwork.models.streaming.Error",
    "ميشورك_موديلس_ستريمينج_كروب_يماج_ريسبونس": "meshwork.models.streaming.CropImageResponse",
    "ميشورك_موديلس_ستريمينج_ملف_كونتينت_مقطع": "meshwork.models.streaming.FileContentChunk",
    "ميشورك_موديلس_ستريمينج_ميساج": "meshwork.models.streaming.Message",
    "ميشورك_موديلس_ستريمينج_يفينت": "meshwork.models.streaming.Event",
    "ميشورك_موديلس_سيسيونس_سيسيون_بروفيل": "meshwork.models.sessions.SessionProfile",
    "ميشورك_موديلس_سيسيونس_ورج_ريف": "meshwork.models.sessions.OrgRef",
    "ميشورك_موديلس_كونتيكستس_ملف_بوربوس": "meshwork.models.contexts.FilePurpose",
    "ميشورك_موديلس_هاو_أنواع_بارم_بيانات": "meshwork.models.houTypes.parmData",
    "ميشورك_موديلس_هاو_أنواع_بارم_تيمبلات_نوع": "meshwork.models.houTypes.parmTemplateType",
    "ميشورك_موديلس_هاو_أنواع_بارم_كوند_نوع": "meshwork.models.houTypes.parmCondType",
    "ميشورك_موديلس_هاو_أنواع_بارم_لوك": "meshwork.models.houTypes.parmLook",
    "ميشورك_موديلس_هاو_أنواع_بارم_نامينج_ستشيم": "meshwork.models.houTypes.parmNamingScheme",
    "ميشورك_موديلس_هاو_أنواع_بيانات_بارم_نوع": "meshwork.models.houTypes.dataParmType",
    "ميشورك_موديلس_هاو_أنواع_رامب_بارم_نوع": "meshwork.models.houTypes.rampParmType",
    "ميشورك_موديلس_هاو_أنواع_رامب_باسيس": "meshwork.models.houTypes.rampBasis",
    "ميشورك_موديلس_هاو_أنواع_سكريبت_لانجواج": "meshwork.models.houTypes.scriptLanguage",
    "ميشورك_موديلس_هاو_أنواع_فولدير_نوع": "meshwork.models.houTypes.folderType",
    "ميشورك_موديلس_هاو_أنواع_كولور_نوع": "meshwork.models.houTypes.colorType",
    "ميشورك_موديلس_هاو_أنواع_لابيل_بارم_نوع": "meshwork.models.houTypes.labelParmType",
    "ميشورك_موديلس_هاو_أنواع_ملف_نوع": "meshwork.models.houTypes.fileType",
    "ميشورك_موديلس_هاو_أنواع_مينو_نوع": "meshwork.models.houTypes.menuType",
    "ميشورك_موديلس_هاو_أنواع_نص_بارم_نوع": "meshwork.models.houTypes.stringParmType",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات": "meshwork.models.houClasses.ParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.ParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.ParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جمّع": "meshwork.models.houClasses.ParmTemplateGroup",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جمّع_أضف_بارم_تيمبلات": "meshwork.models.houClasses.ParmTemplateGroup.addParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جمّع_ألحق": "meshwork.models.houClasses.ParmTemplateGroup.append",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جمّع_بارم_تيمبلاتيس": "meshwork.models.houClasses.ParmTemplateGroup.parmTemplates",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جمّع_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.ParmTemplateGroup.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_جمّع_ينتريس": "meshwork.models.houClasses.ParmTemplateGroup.entries",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_ضبط_اربط_ويث_التالي": "meshwork.models.houClasses.ParmTemplate.setJoinWithNext",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_ضبط_تاب_كونديتيونال": "meshwork.models.houClasses.ParmTemplate.setTabConditional",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_ضبط_تاجس": "meshwork.models.houClasses.ParmTemplate.setTags",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_ضبط_سكريبت_رد_نداء": "meshwork.models.houClasses.ParmTemplate.setScriptCallback",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_ضبط_سكريبت_رد_نداء_لانجواج": "meshwork.models.houClasses.ParmTemplate.setScriptCallbackLanguage",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_ضبط_كونديتيونال": "meshwork.models.houClasses.ParmTemplate.setConditional",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_ضبط_هيلب": "meshwork.models.houClasses.ParmTemplate.setHelp",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_هيد": "meshwork.models.houClasses.ParmTemplate.hide",
    "ميشورك_موديلس_هاو_كلاسيس_بارم_تيمبلات_هيد_لابيل": "meshwork.models.houClasses.ParmTemplate.hideLabel",
    "ميشورك_موديلس_هاو_كلاسيس_بوتون_بارم_تيمبلات": "meshwork.models.houClasses.ButtonParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_بوتون_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.ButtonParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_بوتون_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.ButtonParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_بيانات_بارم_تيمبلات": "meshwork.models.houClasses.DataParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_بيانات_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.DataParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_بيانات_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.DataParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_توجل_بارم_تيمبلات": "meshwork.models.houClasses.ToggleParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_توجل_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.ToggleParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_توجل_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.ToggleParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_رامب_بارم_تيمبلات": "meshwork.models.houClasses.RampParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_رامب_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.RampParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_رامب_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.RampParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_رامب_بارم_تيمبلات_ضبط_تاجس": "meshwork.models.houClasses.RampParmTemplate.setTags",
    "ميشورك_موديلس_هاو_كلاسيس_رامب_بارم_تيمبلات_فيل_رامب_ديفاولتس": "meshwork.models.houClasses.RampParmTemplate.fillRampDefaults",
    "ميشورك_موديلس_هاو_كلاسيس_سيباراتور_بارم_تيمبلات": "meshwork.models.houClasses.SeparatorParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_سيباراتور_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.SeparatorParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_سيباراتور_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.SeparatorParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_صحيح_بارم_تيمبلات": "meshwork.models.houClasses.IntParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_صحيح_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.IntParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_صحيح_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.IntParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_عشري_بارم_تيمبلات": "meshwork.models.houClasses.FloatParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_عشري_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.FloatParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_عشري_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.FloatParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_بارم_تيمبلات": "meshwork.models.houClasses.FolderParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_بارم_تيمبلات_أضف_بارم_تيمبلات": "meshwork.models.houClasses.FolderParmTemplate.addParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.FolderParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.FolderParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_بارم_تيمبلات_هل_اكتوال_فولدير": "meshwork.models.houClasses.FolderParmTemplate.isActualFolder",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_ضبط_بارم_تيمبلات": "meshwork.models.houClasses.FolderSetParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_ضبط_بارم_تيمبلات_أضف_فولدير_بارم_تيمبلات": "meshwork.models.houClasses.FolderSetParmTemplate.addFolderParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_ضبط_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.FolderSetParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_فولدير_ضبط_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.FolderSetParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_لابيل_بارم_تيمبلات": "meshwork.models.houClasses.LabelParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_لابيل_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.LabelParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_لابيل_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.LabelParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_مينو_بارم_تيمبلات": "meshwork.models.houClasses.MenuParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_مينو_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.MenuParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_مينو_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.MenuParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_نص_بارم_تيمبلات": "meshwork.models.houClasses.StringParmTemplate",
    "ميشورك_موديلس_هاو_كلاسيس_نص_بارم_تيمبلات_جلب_باراميتير_سبيك": "meshwork.models.houClasses.StringParmTemplate.getParameterSpec",
    "ميشورك_موديلس_هاو_كلاسيس_نص_بارم_تيمبلات_جلب_بارم_تيمبلات_سبيك": "meshwork.models.houClasses.StringParmTemplate.getParmTemplateSpec",
    "ميشورك_موديلس_هاو_كلاسيس_نص_بارم_تيمبلات_ضبط_ملف_نوع": "meshwork.models.houClasses.StringParmTemplate.setFileType",
    "ميشورك_موديلس_هاو_كلاسيس_نص_بارم_تيمبلات_ضبط_نص_نوع": "meshwork.models.houClasses.StringParmTemplate.setStringType",
}

MESHWORK_CONSTS = {
    "ميشورك_اوتوماتيون_ادابتيرس_NATS_URL": "meshwork.automation.adapters.NATS_URL",
    "ميشورك_اوتوماتيون_وتيلس_NATS_URL": "meshwork.automation.utils.NATS_URL",
    "ميشورك_اوتوماتيون_وتيلس_NATS_نتيجة_سوبجيكت": "meshwork.automation.utils.NATS_RESULT_SUBJECT",
    "ميشورك_اوتوماتيون_وتيلس_بروسيس_GUID": "meshwork.automation.utils.PROCESS_GUID",
    "ميشورك_اوتوماتيون_وتيلس_لوكاتيون": "meshwork.automation.utils.LOCATION",
    "ميشورك_اوتوماتيون_وتيلس_ينفيرونمينت": "meshwork.automation.utils.ENVIRONMENT",
    "ميشورك_موديلس_هاو_أنواع_بارم_نامينج_ستشيم_RGBA": "meshwork.models.houTypes.parmNamingScheme.RGBA",
    "ميشورك_موديلس_هاو_أنواع_بارم_نامينج_ستشيم_UVW": "meshwork.models.houTypes.parmNamingScheme.UVW",
    "ميشورك_موديلس_هاو_أنواع_بارم_نامينج_ستشيم_XYWH": "meshwork.models.houTypes.parmNamingScheme.XYWH",
    "ميشورك_موديلس_هاو_أنواع_بارم_نامينج_ستشيم_XYZW": "meshwork.models.houTypes.parmNamingScheme.XYZW",
    "ميشورك_موديلس_هاو_أنواع_كولور_نوع_HSL": "meshwork.models.houTypes.colorType.HSL",
    "ميشورك_موديلس_هاو_أنواع_كولور_نوع_HSV": "meshwork.models.houTypes.colorType.HSV",
    "ميشورك_موديلس_هاو_أنواع_كولور_نوع_LAB": "meshwork.models.houTypes.colorType.LAB",
    "ميشورك_موديلس_هاو_أنواع_كولور_نوع_RGB": "meshwork.models.houTypes.colorType.RGB",
    "ميشورك_موديلس_هاو_أنواع_كولور_نوع_XYZ": "meshwork.models.houTypes.colorType.XYZ",
}

IMPORT_MODULES = ['meshwork', 'meshwork.auth.authorization', 'meshwork.automation.adapters', 'meshwork.automation.models', 'meshwork.automation.utils', 'meshwork.automation.workflow', 'meshwork.client_ops', 'meshwork.compile.rpsc', 'meshwork.funcs', 'meshwork.models.assets', 'meshwork.models.contexts', 'meshwork.models.houClasses', 'meshwork.models.houTypes', 'meshwork.models.params', 'meshwork.models.sessions', 'meshwork.models.streaming', 'meshwork.runtime.decorators', 'meshwork.runtime.params', 'meshwork.source_types', 'meshwork.sources.memory']
IMPORT_CHECK = r"(?<![\w.])(?:meshwork)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MESHWORK_HELP = [
    "# meshwork - مكتبة meshwork للغة APL",
]

_MESHWORK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meshwork_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MESHWORK_CONSTS:
        return MESHWORK_CONSTS[word]
    if word in MESHWORK_FUNCS:
        return MESHWORK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MESHWORK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MESHWORK_TOKEN.sub(_meshwork_replace, text)
