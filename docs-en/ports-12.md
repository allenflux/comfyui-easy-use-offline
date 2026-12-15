# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy anythingIndexSwitch](#node-111) | `easy anythingIndexSwitch` | 1 / 20 | `*` |
| [easy conditioningIndexSwitch](#node-112) | `easy conditioningIndexSwitch` | 1 / 20 | `CONDITIONING` |
| [easy imageIndexSwitch](#node-113) | `easy imageIndexSwitch` | 1 / 20 | `IMAGE` |
| [easy textIndexSwitch](#node-114) | `easy textIndexSwitch` | 1 / 20 | `STRING` |
| [easy compare](#node-115) | `easy compare` | 0 / 3 | `BOOLEAN` |
| [easy mathFloat](#node-116) | `easy mathFloat` | 3 / 0 | `FLOAT` |
| [easy mathInt](#node-117) | `easy mathInt` | 3 / 0 | `INT` |
| [easy mathString](#node-118) | `easy mathString` | 4 / 0 | `BOOLEAN` |
| [easy simpleMath](#node-119) | `easy simpleMath` | 1 / 3 | `INT` · `FLOAT` · `BOOLEAN` |
| [easy simpleMathDual](#node-120) | `easy simpleMathDual` | 2 / 4 | `INT` · `FLOAT` |

<a name="node-111"></a>

### easy anythingIndexSwitch

Workflow ID `easy anythingIndexSwitch` · Menu `EasyUse/Logic/Index Switch`

![easy anythingIndexSwitch · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `index` | `INT` | 0 to 9 |
| Optional | `value0` | `*` | Wildcard |
| Optional | `value1` | `*` | Wildcard |
| Optional | `value2` | `*` | Wildcard |
| Optional | `value3` | `*` | Wildcard |
| Optional | `value4` | `*` | Wildcard |
| Optional | `value5` | `*` | Wildcard |
| Optional | `value6` | `*` | Wildcard |
| Optional | `value7` | `*` | Wildcard |
| Optional | `value8` | `*` | Wildcard |
| Optional | `value9` | `*` | Wildcard |
| Optional | `value10` | `*` | Wildcard |
| Optional | `value11` | `*` | Wildcard |
| Optional | `value12` | `*` | Wildcard |
| Optional | `value13` | `*` | Wildcard |
| Optional | `value14` | `*` | Wildcard |
| Optional | `value15` | `*` | Wildcard |
| Optional | `value16` | `*` | Wildcard |
| Optional | `value17` | `*` | Wildcard |
| Optional | `value18` | `*` | Wildcard |
| Optional | `value19` | `*` | Wildcard |
| Output 1 | `value` | `*` | Wildcard |

<a name="node-112"></a>

### easy conditioningIndexSwitch

Workflow ID `easy conditioningIndexSwitch` · Menu `EasyUse/Logic/Index Switch`

![easy conditioningIndexSwitch · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `index` | `INT` | 0 to 9 |
| Optional | `cond0` | `CONDITIONING` | Conditioning |
| Optional | `cond1` | `CONDITIONING` | Conditioning |
| Optional | `cond2` | `CONDITIONING` | Conditioning |
| Optional | `cond3` | `CONDITIONING` | Conditioning |
| Optional | `cond4` | `CONDITIONING` | Conditioning |
| Optional | `cond5` | `CONDITIONING` | Conditioning |
| Optional | `cond6` | `CONDITIONING` | Conditioning |
| Optional | `cond7` | `CONDITIONING` | Conditioning |
| Optional | `cond8` | `CONDITIONING` | Conditioning |
| Optional | `cond9` | `CONDITIONING` | Conditioning |
| Optional | `cond10` | `CONDITIONING` | Conditioning |
| Optional | `cond11` | `CONDITIONING` | Conditioning |
| Optional | `cond12` | `CONDITIONING` | Conditioning |
| Optional | `cond13` | `CONDITIONING` | Conditioning |
| Optional | `cond14` | `CONDITIONING` | Conditioning |
| Optional | `cond15` | `CONDITIONING` | Conditioning |
| Optional | `cond16` | `CONDITIONING` | Conditioning |
| Optional | `cond17` | `CONDITIONING` | Conditioning |
| Optional | `cond18` | `CONDITIONING` | Conditioning |
| Optional | `cond19` | `CONDITIONING` | Conditioning |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-113"></a>

### easy imageIndexSwitch

Workflow ID `easy imageIndexSwitch` · Menu `EasyUse/Logic/Index Switch`

![easy imageIndexSwitch · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `index` | `INT` | 0 to 9 |
| Optional | `image0` | `IMAGE` | Image batch |
| Optional | `image1` | `IMAGE` | Image batch |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image4` | `IMAGE` | Image batch |
| Optional | `image5` | `IMAGE` | Image batch |
| Optional | `image6` | `IMAGE` | Image batch |
| Optional | `image7` | `IMAGE` | Image batch |
| Optional | `image8` | `IMAGE` | Image batch |
| Optional | `image9` | `IMAGE` | Image batch |
| Optional | `image10` | `IMAGE` | Image batch |
| Optional | `image11` | `IMAGE` | Image batch |
| Optional | `image12` | `IMAGE` | Image batch |
| Optional | `image13` | `IMAGE` | Image batch |
| Optional | `image14` | `IMAGE` | Image batch |
| Optional | `image15` | `IMAGE` | Image batch |
| Optional | `image16` | `IMAGE` | Image batch |
| Optional | `image17` | `IMAGE` | Image batch |
| Optional | `image18` | `IMAGE` | Image batch |
| Optional | `image19` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-114"></a>

### easy textIndexSwitch

Workflow ID `easy textIndexSwitch` · Menu `EasyUse/Logic/Index Switch`

![easy textIndexSwitch · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `index` | `INT` | 0 to 9 |
| Optional | `text0` | `STRING` | Connected input |
| Optional | `text1` | `STRING` | Connected input |
| Optional | `text2` | `STRING` | Connected input |
| Optional | `text3` | `STRING` | Connected input |
| Optional | `text4` | `STRING` | Connected input |
| Optional | `text5` | `STRING` | Connected input |
| Optional | `text6` | `STRING` | Connected input |
| Optional | `text7` | `STRING` | Connected input |
| Optional | `text8` | `STRING` | Connected input |
| Optional | `text9` | `STRING` | Connected input |
| Optional | `text10` | `STRING` | Connected input |
| Optional | `text11` | `STRING` | Connected input |
| Optional | `text12` | `STRING` | Connected input |
| Optional | `text13` | `STRING` | Connected input |
| Optional | `text14` | `STRING` | Connected input |
| Optional | `text15` | `STRING` | Connected input |
| Optional | `text16` | `STRING` | Connected input |
| Optional | `text17` | `STRING` | Connected input |
| Optional | `text18` | `STRING` | Connected input |
| Optional | `text19` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | Text |

<a name="node-115"></a>

### easy compare

Workflow ID `easy compare` · Menu `EasyUse/Logic/Math`

![easy compare · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Optional | `comparison` | `COMBO` | Dropdown |
| Output 1 | `boolean` | `BOOLEAN` | Boolean |

<a name="node-116"></a>

### easy mathFloat

Workflow ID `easy mathFloat` · Menu `EasyUse/Logic/Math`

![easy mathFloat · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a` | `FLOAT` | Float |
| Required | `b` | `FLOAT` | Float |
| Required | `operation` | `COMBO` | Dropdown |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-117"></a>

### easy mathInt

Workflow ID `easy mathInt` · Menu `EasyUse/Logic/Math`

![easy mathInt · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a` | `INT` | Integer |
| Required | `b` | `INT` | Integer |
| Required | `operation` | `COMBO` | Dropdown |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-118"></a>

### easy mathString

Workflow ID `easy mathString` · Menu `EasyUse/Logic/Math`

![easy mathString · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a` | `STRING` | Text |
| Required | `b` | `STRING` | Text |
| Required | `operation` | `COMBO` | Dropdown |
| Required | `case_sensitive` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-119"></a>

### easy simpleMath

Workflow ID `easy simpleMath` · Menu `EasyUse/Logic/Math`

![easy simpleMath · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `STRING` | Text |
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Optional | `c` | `*` | Wildcard |
| Output 1 | `int` | `INT` | Integer |
| Output 2 | `float` | `FLOAT` | Float |
| Output 3 | `boolean` | `BOOLEAN` | Boolean |

<a name="node-120"></a>

### easy simpleMathDual

Workflow ID `easy simpleMathDual` · Menu `EasyUse/Logic/Math`

![easy simpleMathDual · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value1` | `STRING` | Text |
| Required | `value2` | `STRING` | Text |
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Optional | `c` | `*` | Wildcard |
| Optional | `d` | `*` | Wildcard |
| Output 1 | `int1` | `INT` | Integer |
| Output 2 | `float1` | `FLOAT` | Float |
| Output 3 | `int2` | `INT` | Integer |
| Output 4 | `float2` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
