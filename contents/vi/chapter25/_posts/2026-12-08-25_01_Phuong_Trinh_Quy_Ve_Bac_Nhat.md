---
layout: post
title: "Phương trình quy về phương trình bậc nhất một ẩn"
chapter: '25'
order: 1
lang: vi
categories:
- chapter25
lesson_type: required
excerpt: "Cách giải phương trình tích A(x)B(x) = 0 và phương trình chứa ẩn ở mẫu với bước tìm điều kiện xác định và đối chiếu nghiệm."
---

Một phương trình bậc cao như $(2x - 4)(x + 3) = 0$ hay phương trình có phân thức $\dfrac{2}{x - 1} = 1 + \dfrac{1}{x + 2}$ không phải bậc nhất, nhưng chỉ bằng cách phân tích thành tích hoặc khử mẫu thức, ta đều đưa được chúng về những phương trình bậc nhất quen thuộc.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thành thạo **phương trình tích** $A(x) \cdot B(x) = 0$ và các phương trình đưa được về phương trình tích;
- tìm **điều kiện xác định (ĐKXĐ)** của phương trình chứa ẩn ở mẫu;
- quy đồng, khử mẫu và **đối chiếu điều kiện xác định** để loại bỏ nghiệm ngoại lai.

</div>

## Phương trình tích

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Phương trình tích).** Một tích bằng $0$ khi và chỉ khi có ít nhất một thừa số bằng $0$:

$$A(x) \cdot B(x) = 0 \iff A(x) = 0 \quad \text{hoặc} \quad B(x) = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải phương trình: $x^2 - 5x + 6 = 0$.

Phân tích vế trái thành nhân tử: $(x - 2)(x - 3) = 0 \iff x - 2 = 0$ hoặc $x - 3 = 0 \iff x = 2$ hoặc $x = 3$.
Vậy tập nghiệm của phương trình là $S = \{2; 3\}$.
</div>

## Phương trình chứa ẩn ở mẫu

1. **Bước 1:** Tìm **điều kiện xác định (ĐKXĐ)** của phương trình (mọi mẫu thức khác $0$).
2. **Bước 2:** Quy đồng mẫu hai vế rồi **khử mẫu**.
3. **Bước 3:** Giải phương trình vừa nhận được.
4. **Bước 4:** Đối chiếu với ĐKXĐ và kết luận nghiệm (loại nghiệm vi phạm ĐKXĐ).

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Giải phương trình: $\dfrac{x + 1}{x - 1} - \dfrac{2}{x + 1} = \dfrac{x^2 + 3}{x^2 - 1}$.

- ĐKXĐ: $x \neq 1$ và $x \neq -1$.
- Mẫu chung: $(x - 1)(x + 1)$. Quy đồng và khử mẫu:
  $$(x + 1)^2 - 2(x - 1) = x^2 + 3 \iff x^2 + 2x + 1 - 2x + 2 = x^2 + 3 \iff 3 = 3\text{ (luôn đúng!)}.$$
- Vì $3 = 3$ đúng với mọi $x$, đối chiếu ĐKXĐ ta kết luận: phương trình nghiệm đúng với **mọi $x \neq \pm 1$**.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải phương trình: $(3x - 6)(x + 4) = 0$.

<details>
<summary>Đáp án</summary>

$3x - 6 = 0 \implies x = 2$, hoặc $x + 4 = 0 \implies x = -4$. Tập nghiệm $S = \{-4; 2\}$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $x(x - 3) + 2(x - 3) = 0$.

<details>
<summary>Đáp án</summary>

Đặt $(x - 3)$ làm nhân tử chung: $(x - 3)(x + 2) = 0 \implies x = 3$ hoặc $x = -2$.

</details>

**Bài tập 3 (Vận dụng).** Giải phương trình chứa ẩn ở mẫu: $\dfrac{x}{x - 2} - \dfrac{2}{x - 2} = 3$.

<details>
<summary>Đáp án</summary>

ĐKXĐ: $x \neq 2$.
Quy đồng và khử mẫu: $x - 2 = 3(x - 2) \iff x - 2 = 3x - 6 \iff 2x = 4 \iff x = 2$.
Giá trị $x = 2$ **không thoả mãn** ĐKXĐ ($x \neq 2$) nên bị loại. Vậy phương trình **vô nghiệm**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phương trình tích: $A(x)B(x) = 0 \iff A(x) = 0$ hoặc $B(x) = 0$.
- Phương trình chứa ẩn ở mẫu **bắt buộc** tìm ĐKXĐ ở đầu bài và **đối chiếu loại nghiệm ngoại lai** ở cuối bài.
</div>
