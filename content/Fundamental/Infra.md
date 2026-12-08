---
title: 🌏 Infra
summary:
date: 2025-05-06 19:57:59 +0100
updated: 2026-05-30 11:54:33
tags: deep_knowledge
---
# DevOps

## 데브옵스의 목표

![devops](../img/devops.png)

> 개발자로 구성된 소규모 팀이 기능을 독립적으로 구현하고, 프로덕션과 유사한 환경에서 정확성을 검증하며, 코드를 프로덕션 환경으로 빠르고 안전하게 배포하는 것이다.
>
> - Devops Handbook (https://johngrib.github.io/wiki/devops/)

- [[Infra]] - Cloud
- [[Container]]
- [Operating / Maintaining](#운영)
- [CI / CD](#빌드와 배포)
- Fail Tolerance / Chaos
- Monitoring / Observability
- Security
- SLA / SLO / SLI


## DevOps

- Build automation
- Quickly release
- Test automation
- Feed back
- 그리고 문화로서 개발자가 직접 개발한 것을 직접 빌드할 수 있는 환경을 만들어준다

what is benefit of devops
- makes team source useful.
- developer think only source version control system(git, etc)
- easy deploy, easy rollback, feedback

DevOps' goal is for a small team of developers to implement functions
independently, verify accuracy in a production-like environment, and distribute
code quickly and securely to the production environment.

#### 데브옵스는 린, 에자일의 연장선
- 예전에 제품 출시까지 오래 걸리고 회사 전체가 움직이던 것이 리스크가 있고 느려서 시대에 뒤처진다는 것에서 대응
- 개발과 운영을 분리된 것이 아니라 제품 출시에 있어서 같이 진행되어야 하는 것으로 보고 통합하는 문화
- 각 팀으로 분리하는 것이 아니라 같은 팀으로 묶여서 협업하는 문화
	- 개발자가 운영도 하는 업무의 확장으로 느끼지 않고, 제품 전반적인 관리를 참여하는 문화가 되도록 해야겠다
	- 사용자와 interaction을 늘리는 것인데, 현실적으로 개발자가 마케팅을 같이 하는 것은 무리가 있다. 개발과 마케팅의 간극을 줄이고, 응집력을 높이게 하는 것이 DevOps engineer의 역할일 것 같다.

DevOps is the union of people, process, and products to enable continuous delivery of value to your end users.
- Deployment frequency - faster time to market
- Lower change failure rate - faster lend time for changes
- Increase Revenue
- Faster Mean time to recover

[[History#Devops came from agile 2009]]

#### 포지션으로서의 데브옵스
인프라, CI/CD 파이프라인을 구성 및 관리하고 개발을 편하게 하기 위한 도구들을 개발하고 관리하는 포지션
- 개발자들이 개발에만 집중하고 빠르고 편하게 개발할 수 있도록 돕는다
- 개발자들이 개발에만 집중하지만 고객과의 interaction은 가깝게 느낄 수 있도록 한다.

사람과 사람을 장벽 없이 연결 시키는 작업
- 제품 개발에 참여하는 인원들 간의 장애물을 낮추기 위해 노력

데브옵스는 다른 영역도 취미로 하는게 좋겠다. 다른 작업을 편하게 해주는게 대브옵스의 목표라고 생각
- 사용자에게 바로 영향이 가는 서버를 운영할 때 데브옵스는 어떻게 해야 할까
- 데브옵스는 포지션으로서 존재할 필요가 있는가?
- 데브옵스는 qa엔지니어와 가깝나 백엔드와 가깝나

#### 데브옵스의 필요성
작은 기업에서는 기획,개발,qa,데브옵스를 나누지 않을 것이고 규모가 커져야 qa엔지니어의 필요성을 느끼는 듯싶다
서버가 코드화되면서 개발자가 서버를 관리하기 쉬워졌다
그래서 백엔드가 서버도 관리할 수 있게 되었는데 백엔드와 데브옵스를 분리할 필요가 있을까?
프론트가 nodejs와 함께 백엔드를 할 수 있게 되었는데 그런 풀스택 개발자는 엔터프라이즈에서도 먹히잖아?

규모가 커짐에 따라 세부적으로 역할을 나누는 것이 일반적이지만 데브옵스는 엔지니어의 역할 확장으로서 존재해도 되지 않을까? 프론트든 백엔드든 qa이든 서버가 어차피 코드화되어 있다면 같이 신경쓰는게 오히려 관리가 쉽지 않을까? 세분화되고 분리되면 고도화하기 좋긴 하겠다

개발과 운영의 통합은 종속성, 의존성이 아니라 조화다
각 마이크로 서비스도 데이터영역과 서비스 영역이 서로 의존하는게 아니라 조화를 이루게하면 되겠다

개발자로서 데브옵스라면 팀의 소스를 모두 풀링해서 서버에 올리는 것에 신경 쓸 것이고
문화로서 데브옵스라면 각 개발자가 서버에 쉽게 올릴 수 있도록 신경 쓸 것이다

동작은 어차피 서버에서 자동으로 하겠지만, 개발자가 서버에 어떻게 올릴지 설정을 하게 할지, 아니면 운영자가 설정을 할지의 선택요소가 남아있다

개발자가 피드백을 받으려면 개발자가 직접 설정해서 받는쪽이 나을 것 같다. 프로덕션에서 테스트도 해봐야할 것이고, 개발자가 설정하되, 파일 하나로 할 수 있고 쉽게 할 수 있도록 해야겠다

#### 이상적인 개발 프로세스
- 새로운 이커머스 시스템 요청이 들어왔다
- 기존의 라이브러리를 블럭처럼 추가해서 구현한다
- 약간의 업데이트가 필요해서 업데이트를 한다
- 이전의 소스에는 영향이 없다

#### 개발자를 편하게 하기 위한 고민
백엔드는 깃 폴더 내에서 작업하고 푸시하면 이미지가 만들어지고 파이프라인에 들어간다
디비나 다른 프로그램 사용이 필요할 때 바로바로 사용할 수 있어야 하고, 연결과 내부 확인이 바로 되어야 한다
개발과 테스트가 자유자재로 되어야 한다
개발을 하다가 테스트가 필요하면 바로 할 수 있어야 한다

프론트엔드도 깃 폴더 내에서 작업하고 백엔드의 데이터를 마음대로 가져올 수 있어야 한다
라이브러리 관리가 되어야 한다

메인서버의 데이터를 바로 테스트용으로 카피할 수 있으면 좋겠다
그러려면 메인서버의 데이터 자체가 너무 비대해지면 안되겠다

세부설정을 할 수 있게 하되, 기본값은 실제 서버값으로 하면 테스트하기 좋지 않을까?
기본값으로 초기값을 하면 정확한 테스트가 안될 것 같다

테스트 서버의 자원을 로컬에서 할지 공용 풀에서 할지 선택하면 좋겠다

관리 페이지에서 infra 요청을 받고 자동으로 할당 받게 한다.
- 관리페이지 접속 -> 서비스 신청 -> 주소 할당
- 직접 관리할 서버와 서비스를 이용하는 것은 어떻게 나눠야할까


#### 궁금증
- [프론트엔드 서비스를 통합 포인트로 설정할 수 있나?](2025-Archive.md#프론트엔드%20서비스를%20통합%20포인트로%20설정할%20수%20있나?)
- [프론트와 백엔드의 협업은 어떻게 진행되지?](2025-Archive.md#프론트와%20백엔드의%20협업은%20어떻게%20진행되지?)
- [스테이징 단계를 없앨 수 있을까?](2025-Archive.md#without%20stage%20server)

- 자주 쓰는 모듈을 이용해 프로젝트 진행 시 쓰게 되면, 쓰면서 개선한 부분이 이전 프로젝트에 적용되야 할 수도 있고 안되야 할 수도 있다 -> 현행 관리
	- 전체 적용되도록 형태를 잡는다면 이전의 프로젝트에 적용하는 방법은?
  - 이슈트래킹 서비스에 링크와 작업내용을 적고 github과 연동되어 github을 안들어가고 이슈트래킹 서비스에서 인터랙티브하게 동작되면 좋지 않을까
- 시각화를 어떻게 만들어서 업무에 도움이 되게 할 수 있을까
- 데브옵스를 문화로써 받아들인다면. 모두 serverless로 만들어서 마이크로서비스화하는게 서버관리 리소스를 없앨 수 있고, 그럼에도 서버가 필요한 작업은 모놀리스하게 만든다. 중앙 집적 리소스 서버에서 모든 자원을 관리한다.


## 데브옵스 레퍼런스

#### 기업들이 데브옵스 채용 후의 상황 변화된 사례나 데브옵스들의 경험담을 보고싶다
- 데브옵스로서 자료를 모으고 공유하는 방법
	- 흩어진 자료를 모아서 보기 좋게 만드는 작업
	- 모르는 부분을 쉽게 검색할수있는 환경

- https://www.theteams.kr/teams/522/post/63940
	- 데브옵스 채용이라기 보다는 문화를 바꾼 후 코드 관리에 집중함으로써 품질을 높였다.
- https://blog.kmong.com/크몽-모바일-데브옵스-960627d053cf?gi=c89f3ade7b36
	- 경험보다는 어떤 것들을 하고 있는지 잘 정리돼있다.
- https://www.bucketplace.co.kr/post/2020-07-23-오늘의-집사-서버-개발부터-운영까지-전부-다-맡겨-devops팀-리더-쟈니/
	- 데브옵스 팀의 리더의 이야기
- https://www.itworld.co.kr/news/155512
- [Line](https://engineering.linecorp.com/ko/blog/line-ads-devops-culture/)
    - 기획, 코드, 빌드, 테스트, 릴리스, 배포, 운영, 모니터링
    - 기획 - confluence로 관리, kanban에 이슈 매칭, jira로 이슈 트래킹
    - 코드 - git-flow를 간소화해서 develop에 featrue를 붙여 개발 후 master에 병합
        - 코드리뷰 - 이슈트래커 번호, 1명의 승인 필요
    - 빌드, 테스트 - 언어별 기본 test, 요청 응답 테스트, 두 장비가 요청을 보내
      같은 결과를 보내는지 비교(api comparator)
        - PR 생성, 변경 시 단위 테스트
        - 상위 브런치에 머지했을 때 API 테스트
        - 특정 주기마다 테스트 반복
            - 단위 테스트 실패 시 머지 불가 조건
    - 릴리즈, 배포 - 위에서 검증 완료되었는지 한번 더 확인
        - kanban에서 confirm상태가 됐는지 확인하고 deploy로 상태 변경
        - 배포 전에 변경 공지를 등록하고 어떤 변경사항인지 관리자와 공유(메신저)
        - 배포 시작되면 전체 공유
        - 카나리로 배포, 1대에 배포 후 모니터링 되면 3분의 1부터 배포
            - 장애 발생 시 이전 상태로 재배포. PR revert, Tag 제거


---

## 빌드와 배포

#### CI
여러 개발자들의 변경 사항이 하나의 공유 공간에 통합시키는 것이고 나아가서 빌드 및 테스트까지 자동으로 이루어지게 하는 작업

#### CD
공유 공간에 모인 작업 내용을 배포 하는 것. 실제 배포까지 한번에 자동화할 수도 있고, 배포는 시기와 상황에 맞춰 수동으로 할 수도 있다.
배포 현황 확인 및 롤백 관리 필요

CI 서버와 CD 서버를 나눌 필요가 있을까 -> CD는 배포된 내역을 관리하는 대시보드의 필요성이 있다

#### 정량적 제한
- 커밋 전 체크 1초
- 풀 리퀘스트 후 테스트 시간 10분
- 머지 후 배포 10초

ci/cd 선택요소
- pr or push
- 브랜치명
- 스킵
- 배포 형태

버저닝 시 pr마다 버전을 넣으면 금방 100을 넘을 것 같은데? 컨테이너 이미지 만들 때 버저닝 같이 하게 된다

상황 처리
- push, pull request, 특정 branch만 받기

#### CI/CD 정리
1. Plan
2. Develop + test
3. release
4. monitor + Lean

- cicd
	- ci 에는 정적 보안 분석이 강화되었다
		- 컨테이너 보안 체크
		- 취약점 분석
		- 라이센스 위반 분석
	- cd 에는 배포 후 검증이 강화되었다
		- canary 등으로 배포하는 과정도 이 안에 포함되고
		- 배포 후 수치 체크해서 문제 생기면 자동 롤백
		- 스모크 테스트 검증
- 에이전트에게 깃랩 mr 링크들을 던져주면
	- 프로젝트별로 나눠서 asana 글 올리고 (양식만 첨부해놓으면)
	- mr 머지하고
	- 파이프라인 돌리고
	- 채팅 보내고 (플로우 api나 메신저로 보낼 수 있을까)
	- 할 수 있을까
	- playwright 테스트 시나리오 작성 후 테스트까지

- 개발 전 준비
	- 시작 시 쓰는 템플릿 (CI용, 프로젝트용)
		- CI 워크플로우
		- 도커 컴포즈 파일
		- 깃 훅
		- PULL-REQUEST 파일
	- 레포지토리 세팅
		- synk 등 github third party 허가 등록
		- security 정보 등록

- 개발자들의 퍼포먼스를 올리기 위해서 필요한 작업
	- 기능 개발 시
		- git-cz 등 개발편의용 도구
	- 오류 수정 시
	- 새로운 아키텍처 추가 시

- 커밋 전 체크하면 좋을 것
	- 레포지토리에서 10M 이상 파일은 커밋 안되게 하기
	- 마스터에 푸시 막기

- CI 파이프라인에 들어갈 것
	- 정적 분석 (린트, 코딩 컨벤션)
	- 리뷰
	- 테스트 실행
	- 릴리즈 태그 만들기
	- 빌드
	- E2E 테스트
	- 배포
	- _완료 시 커멘트_

- 코드리뷰봇이 처리 가능한 작업
	- 리뷰
	- 시큐리티 관리
	- 유사한 작업 안내
	- 요구사항과 처리확인

- CD 파이프라인
	- CI 에서 배포된 내용을 관리 및 모니터링

- 레포지토리 관리 AI 봇
	- 버전 관리 -> 이건 작업 내용과는 상관 없어서 따로 이미지 만들어서 처리해야 할 듯
	- 성능 관리 (실행 시간, CI 시간 등)
	- 모니터링 지표 관리
	- 문서화
	- 이미지 관리
	- 오래된 브랜치 관리
	- 리포트 (코드 변경 수, 패키지 크기)

#### 이상적인 개발 - 배포 환경

> 그러면 이번 장에서는 이런 현대의 서버 개발 환경이 어떻게 구성되는지를 살펴보기로 한다. 다음과 같은 시나리오를 생각해보자. "개발자가 아침에 출근해서 책상 앞에 앉아서 노트북을 켜고 **로그인을 한다.** IDE 도구인 이클립스를 실행하면 이슈 트랙킹 도구와 연결되어 **오늘 해야 할 일들이 자동으로 리스트 업 된다.** 개발자는 그중에서 하나의 태스크를 가져와서 내용을 확인한다. 해당 태스크의 상태를 진행 중(In Progress) 상태로 바꾸고, 소스 코드 관리 시스템에서 최신 소스 코드를 내려받는다. 로직을 구현하고, 코드를 검증하기 위해서 단위 테스트 코드를 작성하여 테스트까지 수행한 후 정상적으로 작동하는 것을 확인한 후에 다시 소스 코드 관리 시스템에 **코드를 반영 요청**을 한다. 반영 요청을 즉시, 자신의 **선배 개발자에게 통보**가 되고 선배 개발자는 해당 개발자가 변경한 코드의 내용을 형상관리 시스템에서 확인하고 시스템을 통해서 코드에 대한 **피드백을 적어 놓는다.** 코드 상에 문제가 없으면 코드 반영을 허가하고 변경 부분은 전체 소스 관리 시스템에 반영된다. 코드가 반영되면 중앙화된 자동 빌드 시스템에서 코드를 내려받아서 컴파일 및 **테스트 서버에 자동으로 배포**하고, 이미 정의된 테스트를 수행한다. 테스트가 끝나면 전체 소스 코드 줄 수 중에 어느 줄이 테스트가 되었는지, 전체 코드 중 테스트 된 줄 수의 비율 등을 자동으로 측정해서 **리포트를 생성**해 준다. 또한, 자동화된 규칙에 따라서 코드 상에 에러 처리가 안 된 부분이나 명명 규칙(Naming Rule)이 틀린 부분을 자동 검출하여 팀원에게 알려준다. 모든 빌드와 테스트가 끝나면 해당 코드는 **스테이징 (Staging) 환경으로 자동 배포**가 되 고, 변경 부분은 QA 팀에 의해서 테스트를 거친 후에, **매일 밤에 운영 시스템에 반영**된다.
> - (책) 조대협님
- 연계된 서비스의 배포는 어떻게 하고 QA를 진행하지? 자동으로는 안되고 배포 시마다 알려줘야 할 거 같은데
	- 기능이 하나의 서비스에서만 동작하는게 아니라 여러 서비스가 같이 배포되어야 원하는 동작이 되는 경우일때.
		- 이 경우는 역할이 명확히 분리되어 있는게 이상적이긴 하나. 같이 필요한 경우는 의식적인 판단이 필요할 듯 하다.
- 알림이 가면 리뷰를 하고 -> 알림이 쌓이면 이전 알림을 못볼 수 있다 -> 알림 확인은 됐는데 모종의 이유로 배포는 연기해야 하면 이 상황을 다시 전달 -> 이벤트가 다시 전달되고 -> 다시 알림 온다

#### Devops for machine learning
Planning
- Experimentation doesn't exclude planning
- Track work in the same tool as developers
- Provenance / Explainability

Source control
- Everything in source control
- canonical data sources
- ETL/ELT process in code
- Infrastructure as code

CI/CD
- Tests, linting, evaluation and scoring
- Training and experiment runs
- Artifact/model management
- Operationalization and deployment
- Commit - Triggered pipelines

Monitoring and Learning
- Retraining strategy
- Data triggers for CI/CD
- Don't forget performance
- Portability

Data - Preprocessing - Training - Test

## CI

#### CI strategy
- 실패를 먼저 확인한다
	- pull request를 보내고 테스트가 실패하는 것을 먼저 달게 하는 템플릿을 만든다
- build 스테이지와 deploy 스테이지를 분리한다

#### 유용한 툴
* security check(synk)
* codefactor
* codecov
* 도커 이미지 보안 스캔하는 서비스 - docker bench for security
* Find bugs or perform static analysis tool - pychecker, pylint
* [semgrep](https://semgrep.dev/)
* [size limit check](https://github.com/andresz1/size-limit-action)
- [version marking](Team_management#Conventional commits)

#### CI cookbook
- 실패 시 메시지
    - `if: failure()`
- 스킵
    - commit이나 pr에 [ci skip] 또는 [skip ci]를 하면 자동 스킵
- 풀리퀘스트에 코멘트 달기
    - `uses: actions/github-script@0.3.0`
    - `script: github.issues.createComment()`
- 테스트 결과 코멘트 달기
    - coveralls 이용. coveralls bot을 레포에 초대해야한다. 잘 안붙는다
    - codecov 도 있다
    - `uses: romeovs/lcov-reporter-action@v0.2.16`  심플 커버리지 확인
- pull request, push 상황 체크
    - `on: ["push", "pull request"]`
- pull request 생성
    - `uses: repo-sync/pull-request@v2`
    - destination_branch, pr_title, pr_body 등 설정
- 변수 여러줄 저장하기
    ```
    go test -cover -v > output.txt
    body=$(cat output.txt)

    body="${body//'%'/'%25'}"
    body="${body//$'\n'/'%0A'}"
    body="${body//$'\r'/'%0D'}"

    echo "::set-output name=body::$body"
    ```
    - 파일에서 읽으려면 예약된 문자들을 입력해줘야 여러 줄로 인식이 됨
    ```
    echo ::set-output name=stdout::`go test -cover -v`
    ```
    - stdout을 바로 받으려면 이렇게만 해도 된다
- cache
    - actions/cache 이용
    - `if: steps.cache.outputs.cache-hit != 'true'` 로 체크
- terraform 구동
    - `uses: hashicorp/setup-terraform@v1`
    - terraform cloud 토큰 생성 후 이용 가능
- docker repository
    - github repository
    ```
    echo "${{ secrets.GITHUB_TOKEN }}" | docker login docker.pkg.github.com -u ${{ github.actor }} --password-stdin
    VERSION=$(echo "${{ github.ref }}" | sed -e 's,.*/\(.*\),\1,')
    docker push docker.pkg.github.com/${{ github.repository }}:$VERSION
    ```
    - dockerhub repository
    ```
    uses: docker/login-action@v1
    with:
        username:
        password:
    ```
- artifect
	- java build 시 artifact 옵션 추가해서 빌드 산출물을 전달할 때 쓸 수 있다.
	- artifact에서 untracked 옵션은 git에 untracked 된 것들을 담을지 여부다.
		- 근데 이걸 false로 하니까 새로 만든 폴더를 artifact로 못만든다. 빌드파일에 쓰고 싶으면 true로 해야 할 듯
		- 파이프라인 탭에서 artifact를 직접 다운받을 수 있는데 이걸 다운 안받게 하는 방법은 딱히 없는 것 같다. 괜히 안만들고 싶은데.. -> expire 시간을 짧게 하면 됨
		- 빌드는 자동으로 하고 배포는 수동으로 할 때 artifact가 만료되어 버릴 수 있어서 전달이 안될 것 같은데? artifact expired_in 시간을 줄이고 시간 지난 뒤에 해보자
		- -> 마지막으로 실행한 artifact는 시간이 지나도 지워지지 않는다.
	- paths 는 어떤 것을 artifact 할지 인데, ./ 하면 gitlab의 현재 위치의 것들을 모두 한다. 그래서 특정 위치를 잡아줄 수 있다
	- dependencies는 특정한 빌드의 artifact를 받기 위해 필요하다
		- deploy에 dependencies 옵션을 주면 선택된 빌드의 빌드파일이 넘어간다
		- [https://docs.gitlab.com/ee/ci/yaml/index.html#dependencies](https://docs.gitlab.com/ee/ci/yaml/index.html#dependencies)
- [x] make workflow that docker build, tag, push
    - lint, test, analytic test, synk per language
    - stdout에서 markdown으로 출력할 때 줄바꿈 안하고, 컬러도 이상하게 읽힘
    - [x] tag를 생성하고 이를 이용해서 도커에도 적용시켜야 한다
    - 동시에 changelog도 만들어야 한다.
    - [x] github tag와 docker tag 연동시키는 방법 찾기
- 기타
	- [github default context](https://docs.github.com/en/actions/reference/context-and-expression-syntax-for-github-actions#github-context)
	- [awesome-actions](https://github.com/sdras/awesome-actions)
- gitlab ci if 쓰고 싶을때
```yaml
pages:
  script:
    - mkdir public
    - date > public\index.html
    - $CI_COMMIT_REF_NAME >> public\index.html
  artifacts:
    paths:
      - public
  rules:
    - if: '$CI_COMMIT_BRANCH == "master"'
      when: always
    - if: '$CI_COMMIT_BRANCH == null'
      when: never
    - when: manual
```

#### jenkins
- 수동 배포도 되는 것이 장점
- 코드 분리 가능 (github action, circle ci는 불가)
- 선언형과 groovy같은 스크립티드 문법 중 선택해서 쓸 수 있는데, 선언형으로 안되는 것들이 있어서 스크립티드를 써야하는 경우가 있다고 한다.
	- Configuration as code 플러그인을 설치하면 코드로 설정 관리 가능
	- https://tech.kakao.com/2021/07/16/devops-for-msa/

#### CI에서 레포트 만들 때 들어갈 내용
- 소스 코드 정보
    - 신규로 추가한 라인 수, 변경된 라인 수, 소스 코드 파일 개수, 커밋 개수 등
- 소스 코드 정적 분석 데이터
- 소스 코드 빌드 데이터
    - 작업별 빌드/테스트 시간
    - 빌드 성공/실패율, 빌드 로그
    - 빌드 테스트 리포트, 패키지(APK) 정보, 버전 정보
    - 빌드 옵션, 메모리 덤프 데이터
    - 빌드 태스크 의존성 정보
- 빌드 시스템 정보
    - 사용자 시스템 정보(CPU, 메모리)
    - CPU 사용량, 메모리 사용량, 디스크 사용량
    - 빌드 대기 시간, 빌드 장비 활용 시간
- 패키지 크기
- https://engineering.linecorp.com/ko/blog/build-a-continuous-cicd-environment-based-on-data/

#### CI 시 마스터 머지 안됐을 때 방지하기
https://sixmen.com/ko/tech/2022-08-28-1-prevent-deploy-invalid-branch/
- 회사에서는 마스터 머지된거만 배포하긴 한다
- 스테이지 배포 시에는 개인의 신경에 달려있긴 하다. 마스터 머지 안되서 안된적이 있긴 있음

-----------------------------------------------------------------------

## CD

배포 관리
- 배포 현황 파악
- 싱크
- 롤백 등 버전 관리
	- 핫픽스를 어떻게 할 것인가
- 피드백 만들기 필요
- 인프라 구성 코드 관리

#### CI/CD
CD 툴이 따로 필요한가? 어차피 스크립트로 배포는 할 수 있는데
argocd를 보면 배포된 것을 관리하는게 되야 가시성이 생겨서 필요한가
생명주기를 관리해주는 역할도 할 수 있을 듯, 켜고 끄고를 관리자 창에서 관리할 수도 있고

#### 퀵 픽스와 롤백
퀵 픽스는 불합리한 것 같다
급하게 고쳐야한다면 다시 또 문제가 생길 수 있고 간단하게 고쳐진거라면 단계를 건너뛰고 올릴게 아니라 그냥 일반적인 플로우대로 진행하면 될거 같다. 서버에 있는 걸 직접 고치는 것은 요즘에는 잘 안하니까...

큰 릴리즈를 했는데 에러가 발견되서 예전으로 되돌릴 수 없을때 퀵픽스를 하려고 하겠다. 큰 릴리즈를 하고 처음에는 괜찮았다가 뒤늦게 문제가 발견되면 롤백보다는 빨리 조치를 하는게 낫겠다

#### 배포 관리 시 인프라 레포와 코드 레포 분리
프로젝트 레포에는 젠킨스파일처럼 파일 하나만 폴더에 추가해서 pr요청하면 그 파일이 서버에 훅을 보내서 특정 작업들을 실행하도록 한다

파일에는 세부 설정도 가능하지만 기능 on/off 정도만 해도 되도록 하면 좋지 않을까
argocd라고 적어놓으면 배포자동화가 되도록

코드 푸시하는 곳에서 이슈 리스트를 확인하고 코드를 내려받고, 푸시하면 리포트를 받아보게 되는 올인원 툴이 있으면 좋겠다. github action 추적도 되고

관리 쪽에서 개발소스를 컨텍해서 올리는게 더 안전성이 높지 않을까

argocd에서 쿠버네티스 템플릿을 가지고 있고, 코드 레포지토리에서는 이미지만 빌드하게 한다.
- 인프라 레포와 코드 레포의 분리.
- 코드 레포는 ci와 이미지 빌드까지 진행
- 인프라는 자동 감지

1. Basic 폴더를 만들어서 이를 복사해서 쓰도록한다
2. Argocd에서 폴더를 등록한다
3. 배포 완료

인프라 코드도 개발자가 관리하도록 하기 위함.
개발 코드는 컨테이너 이미지 배포하기까지 자동

Prefix로 infra 서비스와 비즈니스 서비스 구분

argocd를 github action에서 실행한다면
소스코드와 인프라코드가 분리되있는데
소스코드 변경을 인프라가 어떻게 알아차릴 수 있지?

소스코드 변경 후 인프라를 다시 건드리면 안된다
인프라는 인프라대로 관리되고, 소프트웨어 업데이트는 소스코드에서 따로 처리되야 한다

인프라 변경 시 변경될 것은 쿠버네티스 셋팅, 서버 셋팅
소스 변경 시 변경될 것은 소프트웨어 버전, 세부 설정

둘 다 쿠버네티스 어플라이를 해야되는 건 같다.

인프라 생성 시 argocd 등록 되도록 하고, 그게 소스코드를 보도록 하면 될까?
1. 레포지토리 생성
2. 도커 빌드
3. 인프라 레포에서 폴더 생성
4. argocd 싱크 등록을 1 레포지토리로 등록
5. 레포지토리 업데이트
6. argocd 동작

퍼플은 3단계 레포 구성으로 가고 있다
- 전체 인프라 레포 (tf)
- Argocd 배포 관리 레포 (deploy-repo)
- 프로젝트 레포 (app)

#### 배포 자동화
- docker package
- maven package
- exe 파일로 package

- ansible로 로컬 배포
- terraform으로 클라우드 배포
- docker 패키징
- argocd

- CD 로 로컬 서버에 배포하는 작업 보안 확인

#### 스테이징 대신 카나리로 직접 테스트
그러면 카나리 하다가 전체가 문제가 생기면 어떻게 하냐는 걱정 생긴다

격리를 잘 하고, 고가용성을 챙기고 데이터 변경으로 인한 영향이 없도록 해야한다

먼저 쿠버네티스, 깃헙을 이용해 개발하다가
팀이 따로 분리되어 전문화 되면 비로소 자체 시스템이 필요하지 않을까

처음에는 여러 역할이 한 팀에 있고, 이 팀들을 관리하는 팀이 있는 구조에서
팀을 관리하는 팀을 관리하는 팀이 필요해지는 시점 정도부터 세부적인 팀의 분리를 하던가, 상위팀이 하위 팀을 위한 툴을 개발하는 팀으로 역할을 하던가 하면 되지 않을까

스테이징 서버 없이 카나리로 테스트
실제환경에서 카나리 테스트

데이터에 문제 생길 것에 대비해서 업데이트 시 스냅샷을 찍어놓고 찍은 후 생긴 데이터를 따로 더할 수 있게한다. 문제가 생기면 스냅샷으로 롤백하고 추가된 데이터를 더한다. 스냅샷과 데이터복구가 잘 되는지 검증한다

- 배포와 릴리즈 분리

#### 다른 버전을 사람들이 쓰면 문제가 생긴다
특히 db 처리에서 차이가 있으면 그렇겠다
롤링업데이트는 괜찮은게 맞나?
- 어댑터 패턴이라는 것이 있다
  점진적 업데이트 시 이전 버전의 데이터를 갖고 있다가 출력을 바꿔주는 식

카나리를 먼저 하고 롤링 업데이트를 하면 되지 않을까?
db 같은 업데이트는 카나리로 하는게 좋겠다

#### 모노레포에서 도커 빌드하기
yarn workspace, docker, jenkins

모노레포와 모놀리틱 아키텍처의 차이
- 모노레포는 각각의 단일 서비스가 한 프로젝트 내에서 각각 빌드 가능하다
- 모노레포 안의 디렉토리는 개별적인 서비스로 구동 가능해야한다.
- 모노레포는 의존 라이브러리를 루트에서 관리하되 링크를 걸어준다.

도커파일 하나에 환경변수를 받아서 각각의 서비스를 빌드하도록 할 수 있다.

한 프로젝트 안의 한 서비스를 보통 수정하게 되고, 푸시하면 변경된 서비스의
이미지가 업데이트 되어야 한다.
- lerna 에서는 지원하는 기능일까?
- workspace document는 없는건가?

도커 안에서 어차피 pakage.json을 읽어서 인스톨한다면 링크가 있던 없던 상관없지 않을까
- node module 대신 package.json만 넣는 이유
- 도커의 캐싱 시스템을 이용하는 것인데,
- package.json 파일이 바뀔 때만 npm install을 해줘서 바뀌지 않을 때 시간을 단축 시킨다

workspace 에서 루트에 모두 설치되고 각 서비스에 링크된다

워크스페이스로 참조하고 있는 다른 서비스가 package.json에는 있는데, 실제로
빌드할 때는 없어서 한 서비스 빌드할 때도 넣어줘야한다

#### deploy
서버의 kube config를 가져온다 - private key를 github secret에 등록시키고 scp를
이용한다
변경된 파일을 인식해서 apply 한다

1. 인프라에서 추가를 하면 서비스에 설정파일을 주입한다.
2. 서비스에서 간단한 파일이라도 추가해서 신호를 준다
	- 관건은 서비스를 업데이트 했을 때 따로 설정 없이 인프라가 알아챌 수 있는지인데
	- cron을 계속 한다? 무리...
	    - argocd도 근데 레포지토리를 cron하는 방식 아닌가?
	- argocd로 배포를 하면 처음 등록만 수동으로 해주면 된다.
	- kubernetes를 워크플로우에서 동작하면 argocd 필요 없다
	- argocd가 소스코드 변경을 보는게 아니라 yaml 파일을 보는거라...

지금은 일단 elasticsearch에 dockerfile 빌드할 때 synonym 파일을 집어넣었다
이러면 github과 연동이 안되어서 버전 업데이트 할 때 날아간다.
대응 방법을 생각해야 한다
쿠버네티스 로컬에서 볼륨을 만들어서 연결해도 github에 업데이트는 못한다
cron으로 파일을 파싱해야 할까. 매일 한번씩 카피해서 올려도 될듯


#### 배포 어려운점
- 배치잡이 돌고있을때 새로운 인스턴스가 뜨고 기존 인스턴스가 꺼지는 상황에서 배치잡이 돌고 있어도 강제로 꺼지게 된다

#### 쿼츠 무중단 배포 왜 안되는가
인스턴스 2개 떠있는 상태에서 새로운거 2개가 떴을 때 왜 중복 연동이 될 수 있을까
중복 연동 때문에 쿼츠를 끄고 했던가 미연동 때문에 쿼츠를 끄고 했던가
2개가 떠있는 상태에서 새로운게 떠도 기존게 돌릴 수 있어서 쿼츠의 꼬임 걱정은 안해도된다
새로운 인스턴스가 떴을 때 그 인스턴스에만 쿼츠가 가도록 하게 할 수 있을까? 이렇게 된다해도 새로운 인스턴스가 성공적으로 못떠서 꺼지면 다시 기존 인스턴스에서 쿼츠가 실행될 수 있을까
기존 인스턴스가 종료되기 전에 쿼츠 잡을 성공적으로 완료되면 꺼지게 할 수 없었다
그럼 새 인스턴스가 뜨자마자 쿼츠잡을 이어 받아야 하는데
이런 꼬임이 걱정되서 그냥 끄고 했다
그러면 끄는 거라도 자동으로 해도 될까. 배포 전에 api를 쏜다?
근데 이미 돌고 있는게 있는지 체크하는건 신경 써야 한다

CD 툴이 따로 필요한가? 어차피 스크립트로 배포는 할 수 있는데
argocd를 보면 배포된 것을 관리하는게 되야 가시성이 생겨서 필요한가
생명주기를 관리해주는 역할도 할 수 있을 듯, 켜고 끄고를 관리자 창에서 관리할 수도 있고


-----------------------------------------------------------------------

#### 시나리오
- 상황 1. 개인 프로젝트로 go web server를 구축하여 원격 서버에 배포
- 상황 2. 10인 개발팀이 개발은 compose로 진행하고 배포를 argocd로 배포
- 상황 3. 3명의 개발자가 terraform으로 인프라 관리 및 배포

##### 상황 1
개인 프로젝트로 go web server를 구축하여 원격 서버에 배포 시 에러가 발생한 상황
- 브랜치별 개발 - 푸시 - 정적 테스트 - 배포 - 릴리즈
- 릴리즈 된 것이 개발팀에 바로 피드백을 줘야 한다
	- 테스트 실패
	- 배포 실패
	- 릴리즈 실패
	- 릴리즈 시 특정 동작 문제 발생
	- 이슈 보고
	- 리소스 부족
	- 외부 라이브러리 문제 발생
- 에러가 생각나서 긴급 수정

##### 상황 2
10인 개발팀이 개발은 compose로 진행하고 배포를 argocd로 배포
- 권한 관리 (개발팀이 경영팀에 마음대로 들여다 볼 필요 없음)
- 휴먼 에러 방지
- 비슷한 템플릿으로 관리

##### 상황 3
3개의 실제서버를 구성해놓고 오토 스케일링 하도록 한다
- 업데이트시 롤링 업데이트를 기반으로 하는데 하나를 카나리로 설정한 다음 서버별 접속 링크를 제공해서 접속현황과 실제 테스트를 진행할 수 있게 한다

개발서버 - 실제서버
단계로 바로 갈 수 있게 하고
개발서버에서 각 파트가 다른파트에 영향을 최대한 안주도록 한다

깃 푸시하면 도커로 테스트하고 풀리퀘스트 머지를 하면 바로 실제서버로 가게하거나 배포 시기를 정해놓는다면 배포큐에 쌓아놓는다

#### CI/CD reference
- https://blogs.oracle.com/developers/adventures-in-cicd-3-running-tests-publishing-test-reports
    - test, failure check,
- https://www.aaron-powell.com/posts/2020-03-23-approval-workflows-with-github-actions/
    - set version, create version file, approval workflows
- https://johnny-mh.github.io/post/standard-version-기반-서비스-배포프로세스
    - commitizen, standard-version, ci pr check, cdn 업로드(?)
    - frontend는 index.html만 배포하면 되겠다. 컨테이너보다 훨씬 가볍다
- https://shivanshs9.me/medium/do-github-acti on-like-a-pro-594bcb813b22
- https://ahnheejong.name/articles/web-developers-flutter-cicd-using-travis-ci/
- https://woowabros.github.io/experience/2018/06/26/bros-cicd.html
    - slack bot으로 배포 알림, 릴리즈 확인
- https://www.theteams.kr/teams/7242/post/70736
    - development, qa, deployment로 프로세스 구분
- https://www.slideshare.net/awskorea/cicd-aws-aws-aws-summit-seoul-2019
    - 소스 빌드 테스트 프로덕션으로 프로세스 구분
- https://roseline.oopy.io/dev/github-action-cahce
    - size-limit-check 해주는 js용 action이 있다
- https://velog.io/@hax0r/Node-프로덕트-퀄리티를-높이는-협업-방법-q29zo12w
    - commitlint, semantic release, husky 사용하자
- [banksalad](https://blog.banksalad.com/tech/become-an-organization-that-deploys-1000-times-a-day/)
    - pr 횟수를 모니터링, slack의 대화내용에서 파싱
    - git-flow를 간소화
    - gomplate
    - build - lint, test, docker image build
    - deploy용 bot을 만들어 사용
        - status, deploy, history 기능 지원
- meshkorea
	- 젠킨스파일을 각 레파지토리에 추가해서 파일 하나로 CI/CD 작업을 연결한다
	- tag 기반으로 젠킨스에 훅을 보낸다
	- 메뉴얼로 바로 배포하는 옵션도 있다
	- kubernetes 레포와 소스코드 레포를 분리했다
	- helm 의 values만 수정해서 관리할 수 있게 했다

#### github이나 jenkins, travis에서 ci/cd 노하우를 공유할 것 같은데 찾아보자
- [travis ci blog](https://blog.travis-ci.com/)


## TODO

#### 인프라용 cookiecutter (처음 프로젝트 만들 때 세팅 해주는 도구. 리액트에서 cra 처럼)
- ci/cd pipeline
- ansible script
- grafana prometheus
- fluentd
- traefik
- some yaml for kubernetes

좀 더 생각해볼 것
- cookiecutter를 인프라용 레포지토리 템플릿으로 만들어서 쓰면 편하지 않을까
	- 프로젝트 생성 시마다 레포지토리를 만들 수도 있지만, 참조해서 쓸 수도 있어야 할 것 같다. 즉, cookiecutter를 쓰지 않더라도 한 번 구축해놓은 인프라를 다른 서비스를 개발할 때도 쓰도록 하는 것이 좋을 것이다.
	- 간단한 커맨드라인 툴을 만들어서 레포지토리의 버전을 읽어와서 적용하고 추가설정파일로 CoC가 되면 되겠다. 근데 이 커맨드라인 툴을 조심히 만들어야겠다.
- CI workflow로 툴을 실행시키고 설정파일이 따로 없으면 내 인프라 설정파일을 보도록?
- 인프라를 따로 두면 각자 설정해야만 하는 것: 서버 주소나 git 주소
- 서비스 종류는 docker를 읽으면 되지 않을까
- 프론트엔드는 lerna, package.json 으로 create-app -> code -> ssg build -> deploy 프로세스가 잘 돼있다.
- 배포처(ex. netlify)에서 github 주소만 넣으면 끝이다.
- 개발 프로세스 전체 과정이 설정파일 하나로 파악되면 좋겠다.
- 기본 테스트 프로세스는 무조건 실행하도록 default로 돼있고, 추가로 원하는 테스트도 할 수 있도록 돼야한다.
- private github 대신 github 같은 것을 실행하도록 해서 주소도 자동으로 얻게하려면 -> 개발자 간 공유가 힘들긴 하겠다.
- 일단 코드로 시스템을 구성할 수 있으면 어떻게든 변환할 수 있다.

#### 고언어 ci cd 파이프라인 모아서 깃헙에 저장
배포는 4가지 경우의 수 제공
로컬(앤서블), 클라우드(테라폼), 깃옵스,

테스트 및 릴리즈는 일반적인 경우 바로 받을 수 있도록

usercontent 링크로 바로 받아서 파일로 만들 수 있도록

이미지로 어떤 것들 제공해주는지 한 눈에 확인


현업에서 필요한 복잡한 CI/CD 구성을 알고 싶다
aws에서 복잡한 구조를 지원하는 것을 어필하기 위해 소개하는 문서가 있을 것 같은데

#### 네이버 통합검색 Devops Agent
- 기존 장애 대응 프로세스
	- 알람 발생 -> 데이터 확인 -> 정보 조합 및 분석
- Devops Agent
	- 장애 상황과 규모를 1분 안에 파악
	- 시급도를 판단해 알람 분류
	- 장애 상황의 분석과정 정리하고 활용
- multi turn 구조
- tool을 llm이 선택해서 쓰도록
- dashboard
- 장애 분석 후 최적의 대응 방안 제시
- 컨텍스트를 관리해 경험의 축적 희망

# 운영

#### 장애 대응
- 인식
- 보고
- 롤백
- 복구
- 피드백

#### Postmortem
대응 후 회고

#### 종료시점을 내가 통제하면 관리가 편해진다
- uvicorn에 종료카운트랑
- karpenter에 expireAfter가 있고, jwtToken 같은 보안쪽에도 만료시간이 정해져있다

#### DevOps vs SRE
DevOps gonna make fast to deploy
SRE gonna maintaining production to reliability

#### SRE
To upgrade site reliability

1. Monitoring
   - Monitoring various content
   - Make automation
2. Performance check

Quick recovery scenario

- Check error 5xx, when error occurred rollback to prev version. And reporting
  error situation. Which are link, behavior, data, code line, build package,
  (commit source)


#### 성과 측정과 개선
- DevOps 성과 지표
	- DORA Metrics
		- Deployment Frequency
		- Lead Time
		- MTTR
		- Change Failure Rate

#### edge case
- 로그 폭발
- 권한 남용
- 시스템 다운
- 네트워크 혼잡

#### 운영까지의 고려
되돌릴 수 있는가
복구할 수 있는가
관리할 사람을 구할 수 있는가
버전관리

#### 프로덕션에 필요한 속성

보안, 개별 설정을 유연하게 하는 것, 관측성
- 되돌릴 수 있는가
- 복구할 수 있는가
- 수습이 가능한가
- 인수인계할 때 무리가 없는가 (사람을 구할 수 있는가)
- 안정성

#### Program
- code with log, test, api
- CI with lint, test, performance, dependency
- CD with deploy
- Monitoring with check node, api, log, performance

#### Need Extra Component
- M/L
- Elasticsearch
- [[Information#무질서한 원숭이(Chaos Monkey)]]

#### reboot report

load average 확인 후 cpu bound인지 memory bound인지 disk i/o문제인지 확인하는 것처럼
문제 감지되면 확인된 기록들을 캡처해서 리포트로 보내주고 재부팅하도록 설정
소프트웨어 로그, 시스템로그도 같이 캡처

#### 구성보다 관습, CoC

설정을 일일이 하기보다 관습적으로 따르게 하고, 설정이 필요할 때만 설정을 하는 방식

같은 약자로 Code of Conduct(행동 규범)이 있어 헷갈릴 수 있다.

#### 오토스케일링
- cpu나 메모리가 70% 이상이면 1대씩 늘리고 30% 미만이면 1대씩 줄이는 방식
- 근데 cpu와 메모리가 한번에 100%가 되는 경우가 왕왕 있음

#### 대규모 서버에서 겪는 문제
- 데이터 : 데이터의 동기화
- CPU : cpu 병목
- 네트워크 : 네트워크 병목

load average를 확인하고 sar을 통해 cpu 문제인지 io문제인지 확인한다

#### 대용량 트래픽
WAS에서 문제가 생길 때 다중화로 해결이 힘든 이유
- 다른 WAS를 찾아야 한다.
- 로그인 정보를 전달해줘야 한다. (세션 클러스터링 필요)
  - 그에 따른 관리 지점 증가

데이터베이스 다중화 힘든 이유
- 동기화

---

- 이커머스 운영 하면서 발생하는 인프라적 이슈
	- 폰트 처리
	- 이미지 프록시
	- 세션 유지
	- IP 전달 (네트워크 연결성)
	- 인프라 개선의 안정성 -> 휴먼에러 줄이는 법, 테스트 후 운영 반영을 자동화 할 방법





## 운영팁

실무에서 얻은 한 줄짜리 경험칙 모음. (출처: diary/purple 노트 + Asana 운영태스크 2021~2026)

#### 알림 / 모니터링 / 트래킹
- 로그를 들어가서 확인해야 하는 케이스 발생 시 → 워크챗 연동 고려
- 이메일에서는 css `position` 속성이 안 먹는다
- 게시 시작일이 지나서 공개하면 알림을 새로 등록해야 하는 케이스가 있다
- 로그는 같은 로직이면 같은 키워드로 남겨서 검색하기 좋게 작성한다
- 2주 이상 업데이트되지 않은 Metric은 콘솔에서 안 보인다
- 알림 에러는 사후 인지 말고 워크쳇으로 실시간 수신되게 한다
- 도메인 변경 시 앱스플라이어/픽셀 템플릿 ID도 함께 수정한다
- 믹스패널 view_product / add_to_cart / 주문완료 이벤트 누락은 전송 안정화로 잡는다
- 매체 픽셀·SDK 스펙 변경은 카카오/네이버/TW360/앱스플라이어 전부 반영한다

#### 배포 / 인프라 / k8s
- argocd에서 namespace 바꿀 때 ingress가 안 지워지면 새 ingress가 안 뜬다 (자동으로 안 됨)
- ingress 생성 시 LB 이름이 32글자 넘으면 안 된다
- 인증서 교체는 시간이 지나면 적용된다 — 캐시가 남아있을 수 있다
- readiness probe는 주기를 짧게, liveness probe는 넉넉하게 해도 괜찮다
- graceful shutdown은 prestop만으로도 일정 수준 효과가 확인된다
- 배포 중 배치잡이 돌고 있으면 인스턴스 교체 때 강제 종료될 수 있다 → 실행 중 배치 없는지 확인 후 배포
- 배치 종료는 실행 중인 건 유지하고 다음 실행만 막는다
- KOP-WEB은 docker로 빌드하면 메모리 에러가 뜬다
- KOP-API의 rover 라이브러리는 ARM 버전을 지원 안 한다
- node_modules 캐싱은 빨라지지만 캐시 다운/업로드가 오래 걸린다
- 와탭(APM)은 모든 인스턴스 말고 리더 인스턴스에만 적용한다

#### 코드 / 백엔드 설계
- 회원가입 같은 핵심 흐름에 외부 사이드이펙트(아사나 태스크 생성 등)를 넣지 않는다 → 제거
- 상품 데이터 null 필드 접근 크래시는 가드 처리한다
- 미리보기 모드는 운영 캐시에 안 걸리게 캐시 우회 처리한다
- 테스트 발송자 조회 같은 값은 하드코딩 말고 서비스 호출로 뺀다
- JPA partial 업데이트 시 디폴트값이 있으면 값을 안 넣으면 그 값으로 변경된다 (주의)
- 하이브리스 모델 필드 변경 시 중간에 마이그레이션을 추가하면 절대 안 된다
- hibernate에서 컬럼 ddl을 바꾸려면 실제 DB의 컬럼 타입을 명시해줘야 한다
- Elasticsearch는 term(exact match)과 match(partial match)를 구분해서 써야 한다
- 엑셀 대량 다운로드는 백엔드 응답을 일찍 처리하고 파일은 쿼츠가 만든다

#### 회원 / 인증
- 소셜 로그인은 콜백 흰화면 / 약관 취소 / 계정 이름 덮어쓰기 예외 분기를 반드시 설계한다
- 카카오 로그인 시 기존 이름이 닉네임으로 덮이지 않게 계정 매칭한다
- 간편가입 중복 이메일이면 막지 말고 사용자 입력을 받아 분기한다
- 삼성브라우저 간헐 로그인 풀림은 ID/PW는 정상임을 확인해 원인 격리 후 홀딩한다
- "이용하기 버튼 연속 호출" 류는 중복 클릭/연속 요청 방어가 필요하다
- 카카오톡 임베드는 기본형으로 되돌릴 수 없다 (카카오 정책) → 전환은 신중히

#### 메시지 발송 (KUMS)
- 발송 직전에 수신거부 여부를 게이트로 체크한다 (사전 필터링만으론 부족)
- 야간 마케팅 발송은 Lambda로 시간대 차단한다 (법적 제한 대응)
- 분당 처리량 병목은 Kinesis→Lambda + seq 처리로 개선한다
- 메시지 적체로 발송이 안 되면 threshold 조정 + 실패 후속 처리 루프를 둔다
- 부서 간 발송은 키를 분리해 충돌을 막는다

#### 이벤트 / 쿠폰 운영
- 쿠폰에 상품 1000개 이상 등록하면 리스트에서 쿠폰 라벨이 안 보인다 (hmc는 막혀있고 개발자 수동 등록만 가능)
- 쿠폰 지급이 실패해도 레디스 카운트는 올라갈 수 있다
- 이벤트 퍼블 코드는 git으로 관리하면 좋다 (퍼블 이슈인지 확인할 때 유리)
- 라이브 중인 이벤트 수정 시 코드 저장 + 캡쳐 떠놓고, 게시는 현업에 요청한다
- 퍼블 작업은 id만 추가하고 class는 안 건드리는 게 좋다 (클래스가 겹칠 수 있어서)
- 쿠폰 참여 카운트는 레디스 값을 바꿔주면서 테스트/QA 할 수 있다
- 정확한 비율로 쿠폰을 주려면 랜덤 말고 순차 지급이 필요하다
- 스테이지 테스트는 운영과 최대한 똑같이 세팅한다 (쿠폰도 운영거 그대로)
- 기획전 수정 시 예약공개여도 시작날짜 기준으로 5분 이내인지 확인해야 한다

#### 버티컬 / 하이브리스 운영
- 동영상 썸네일 미생성은 람다 메모리 부족이 원인 → 메모리 증량
- 오래된 쇼핑알림 데이터는 삭제 배치로 수명주기를 관리한다
- 무형상품(예약)은 취소가능기간 · D-1 알림톡 · 재고카운트까지 세트로 본다
- VIP 등급은 수동 말고 자동 배치 테이블로 관리한다
- 멀티 브랜드는 브랜드별 문구·배너·기능 분기를 상시 대응한다
- 크리마 리뷰는 반품 후 취소 케이스를 별도 처리해야 한다

#### 사내망 / 보안
- 사내망에선 우회보다 정공법(DNS 신청)이 효율적이고, 외부망에선 우회가 빠르다
- Tailscale(UDP 41641 + DERP)은 사내망에서 차단, ZeroTier(UDP 9993 / TCP 443 폴백)는 통과한다
- 권한 에러가 나면 5분 내에 "승인 건인가?" 판단하고 우회보다 승인 요청을 먼저 한다
- yarn/npm certification 에러는 회사 네트워크 변경 때문 → `npm config set cafile ~/KOLON.crt`
- X-Forwarded-Host ≠ Host면 404를 반환한다 (호스트 헤더 위변조 방어)
- CSP에 object-src 'self'를 추가하고, 루트에 CSP 헤더가 있는지 확인한다
- 엑셀/다운로드는 암호 복잡성 강제 + 마스킹을 적용한다
- 미사용 계정은 90일 기준으로 자동 비활성화한다

#### 자동화 / 에이전트 운영
- 기능을 빼는 것이 더 나은 자동화일 수 있다 (안 쓰는 기능 제거도 개선이다)
- 도구 선택은 "되는 것 확인 → 확정 → 넘어가기"가 핵심이다
- 멀티 유저 분리는 메모리 섹션을 구분해서 저장한다
- frontmatter classification을 강제하면 미분류 파일을 🔴 폴백으로 자동 감지할 수 있다
- 가장 많이 반복한 작업이 곧 자동화 1순위다 (반복 임계점 = 자동화 신호)

#### 로컬 / 잡팁
- git pull 충돌을 되돌리고 싶으면 `git merge --abort`
- asdf에서 npm 글로벌 설치는 그때 설정된 노드 버전으로 실행된다 → 버전 맞추고 설치
- 크롬에서 구글 연결 안 될 때 네트워크 게이트웨이 체크를 취소한다


---

# 인프라

## 인프라 레벨

#### 최소한의 인프라
- 정적 페이지
- CDN
- S3 저장소
- 람다
- API Gateway

#### 규모가 커짐에 따라 안정적인 운영을 위한 추가 인프라
- 데이터베이스
- 캐시
- 오토스케일러

#### 강력하게 탄탄한 인프라
- 메시지 큐


## About Cloud
#### 모든것을 위한 클라우드는 없다
- 그럼 트리 구조로 선택 가능한가
- 회귀 가능한 요소는 어떤게 있을까
- 집약 세분화 집약 세분화
- 비용
- 사용자
- 시간
- 공간

#### 정적페이지로 최대한 만들어서 cdn 이용하기
스테이트리스 한건 정적으로, 스테이트풀한건 서버를 사용해야 한다

#### 클라우드는 편리하지만 내부를 통제할 수 없다

클라우드에서는 시스템 자원 관리는 클라우드에 맡김으로써 하드웨어의 효율화에 대한 고민은 생략된다. (캐시와 CPU, DISK 간의 구성에 대해 신경을 못쓴다). 이 부분의 최적화는 생략하는 대신 내 서비스가 잘 실행되느냐에 집중할 수 있다.

- AWS, GCP, AZURE
- server -> lambda -> dynamodb -> server
- web, db, lambda, mq
- cognito
- cloud program micro service - use app engine
- lambda <-> sns server <-> web server

#### 멀티 클라우드로 내 생각을 확장해야 할까 아니면 단일 클라우드에 락인이 되도 될까
- 멀티 클라우드의 복잡성까지는 내가 쓸 일이 없을 것 같다
- 그렇지만 락인은 항상 경계해왔다
- 하지만 AWS 등 단일 클라우드도 이미 생태계가 충분히 성숙해졌다
- AWS에 종속되면 GCP를 못쓰나? 그건 아니다
- 근데 AWS를 쓰는 회사가 GCP를 쓰려고 한다? 그런 일은 잘 없을 것 같다

#### ec2 인스턴스 리소스 요금 항목

인스턴스 유지하는데 비용은 표시된만큼 나오는데 사용하다보면 그 외에 추가 요금이
생긴다
public static ip
bandwidth (per GB)

#### aws 서버들 간 벤치마크

- https://dev.to/yaorenjie/benchmarks-of-aws-ec2-5-4-3-series-1kpl
- C (cpu) / M (general) / R (memory) 시리즈가 있고, 3, 4, 5세대로 발전하고 있다
- 싱글코어에서는 시리즈별 차이는 거의 없다
- AMD 서버는 CPU는 20% 빠르지만 메모리는 25% 느렸다

#### kubernetes 셋팅을 위한 cloud hosting 자원 종류

- control plane (aks, gke ...)
- compute instance (on demand, reserved, spot)
  - kubernetes cluster need at least 3.5GB of RAM
- load balancer
- disk storage
- container registry
- https://georgepaw.medium.com/how-to-run-the-cheapest-kubernetes-cluster-at-1-per-day-9287abb90cee


#### NAT gateway 비용이 은근 많이 나올 수 있음
- 프라이빗망의 인스턴스가 퍼블릭에 접근해야 하는 경우 통신됨
- S3에 업로드/다운로드가 많이 일어난다면 비용 폭탄
	- S3 전용 VPC Endpoint를 쓰면 무료라고 한다
	- S3와 DynamoDB는 Gateway 형식의 Endpoint. VPC당 20개 쓸 수 있음

## Serverless

채팅서비스에서의 람다가 적합하지 않을 수도 있겠다
처음엔 인스턴트성이 강해서 필요할때만 켜지는게 효율적이다 생각했는데
콜드스타트 문제로 처음 응답이 느릴 수 있고
그걸 해결하고자 계속 켜지게하면 사용시간이 늘면서 비용이 늘고 람다를 쓰는 의미가 없어질 수도 있다
GPT도 동일하게 말해준다. 지속실행이 어렵고, 사용자가 많아지면 비용이 급증하고, 웹소켓 상태 관리가 어렵고 높은 지연시간이 있다
- Lambda는 **요청당 비용**이 발생하므로, 사용자마다 개별 Lambda가 떠 있으면 **비용 부담이 큼**

그래서 fargate를 쓰는게 대안이고 redis pub/sub도 써서 메시지 브로드캐스팅용으로 쓰기를 제안한다

데이터베이스는 
- 실시간 메시지 전송은 Elasticache
- 채팅 로그 단순 저장은 DynamoDB, (유저 정보도 여기 저장하지 못할 이유가 없다)
- 채팅방/유저 데이터 관리는 RDS

#### 람다를 기가 막히게 사용하고 싶다 + 큐와 함께

왜 람다가 좋으냐

람다를 써도 될까 람다를 쓰면 안되는 경우

pLimit
팬아웃
큐와의 조합

콜드스타트는 여전히 느리고,
어느순간 트래픽이 폭증하면서 온디멘드와 별반 차이가 없어졌고,
오만 수단을 다 동원해도 배포가 너무 느림

#### 서버리스를 선호
아키텍처를 그릴 때 서버리스로 가능한지 먼저 확인한다
서버리스로 할 수 없는 특징이 없다면 서버리스로 시도한다
관리포인트가 줄어드는점
모듈화가 되어서 다른 서비스 연결이 잘 되는점
가벼운점
작업의 실행을 보장할 수 있다

서버리스로 하기 어려운 특징이 어떤게 있냐면
이번회사를 다니면서 백엔드 서버가 딱 있으니까 좋다고 느낀게 있었다
쿼리로 데이터 관리할 수 있는 점 - 트랜잭션
머신러닝처럼 컴퓨팅 성능이 중요한 경우
실시간성이 중요한 서비스

그래서 람다의 한계를 배우게 된다
- 지속 연결이 필요하면 못 쓴다
- 빠른 응답이 필요하면 못 쓴다

fargate도 서버리스 컨테이너 서버이기 때문에 서버리스를 쓰는거긴 하다

서버가 필요한 작업
- 데이터베이스에 접근
- api 핸들링 (클라이언트에서 가능할듯)
- 모니터링?

#### 람다의 약점
- 느린 시작
- 모노리스에 비해 통신의 비용이 든다(마이크로서비스라면 비슷)

로컬 테스트와 배포된 람다 간에 연결성을 높여보도록 구성해봐야겠다

serverless에 배포 전 로컬 테스트.
배포 후 자동 테스트
배포 후 에러 처리

#### 서버리스 프레임워크 단점
- 도큐먼트
- 어떤 입력값을 쓸 수 있는지 나와있는 문서가 없다
	- cloudformation 값을 참고 할 수 있음

#### 람다를 큰 규모로 사용할 때 뼈대를 잡아주는 프레임워크
- [middy](https://middy.js.org/)
- [aws powertools](https://docs.powertools.aws.dev/lambda/typescript/latest/)

#### serverless-nextjs 를 쓰면 api도 람다로 자동으로 배포해주나?
https://github.com/serverless-nextjs/serverless-next.js

## 비용관리

- s3 gateway endpoint 고려 (내부 통신용)
- eks egress 통신 확인 (nat 통신은 비싸다)
- dynamodb는 월 사용량이 일정하면 provisioned


## AWS

연결된 서비스 : serverless, cloud, gcp, azure, container

### 신규 업데이트 확인

- 신규 업데이트 확인
  - aws blog
  - aws reinvent

### 네트워크

- [[Network]]
- 격리
	- vpc
- 외부 연결

### 컴퓨팅

- 서버
- 컨테이너

### 스토리지

- fully management service
	- rds
	- aurora
- serverless

## VPC

외부 - VPC - AZ - subnet - instance - route table - igw (subnet을 퍼블릭으로 만들어주는 것과 같은 효과) - nat gateway (subnet이 private 상태로 인터넷 연결) - NACL (control ALLOW and DENY) - security group (control only ALLOW)
VPC Flow Logs

- 네트워크 트래픽 정보를 캡쳐한 것을 볼 수 있다
- VPC 안에서 개별로 설정

VPC Peering

- VPC 끼리 통신할 수 있도록 해주는 것

VPC Endpoints

- 외부에 있는 S3에서 VPC Endpoint를 통해서 다른 VPC에 있는 프라이빗 인스턴스에 접근 가능

ENI

- 실질적으로 인스턴스와 Security group, VPC 등이 연결되는 네트워크 인터페이스 장비라고 보면 될 듯

## IAM

IAM = Identity and Access Management, Global Service
Root account created by default
Users - people within your organization, can be grouped
Groups only contain users, not other groups
Users don't have to belong to a group, and user can belong to multiple groups
account id에다가 alias를 달 수 있다 fnckop 처럼
fnckop에 iam 유저로 로그인하면 account id를 같은 걸 쓴다

IAM: Permissions
policies(정책) - contains effect, action, resource, (principal), (sid)
정책은 최소 권한의 원칙으로 관리하는 걸 권장함. 유저가 딱 필요한 권한만 주는 것
정책은 그룹에도 걸 수 있고, 유저에도 걸 수 있음
principal은 account/user/role 중에 특정 대상에만 적용하게 하기 위한 조건

- 근데 그러면 정책 자체가 특정 대상에 걸리는건데 principal이 필요한가?
- 리소스 기반 정책이 있고, 자격 증명 기반 정책이 있다.
- principal은 리소스 기반 정책에 필요하고, 유저나 그룹에 거는건 자격 증명 기반 정책

#### IAM Guidelines & Best Practices

Don't use the root account except for AWS account setup
One physical user = One AWS user
Assign users to groups and assign permissions to groups

Shared Responsibility Model for IAM
AWS가 책임지는 것

- 인프라
- 설정과 취약점 분석
- 컴플라이언스 검증

유저가 책임져야 하는 것

- 유저, 롤, 정책 등에 대한 관리 및 모니터링
- MFA를 사용하는 것
- 키를 자주 바꿔주는 것
- 적절한 권한을 설정하는 것
- 접근에 대한 분석, 권한 리뷰

## Network

#### CIDR 잘 설계 하는 법
- TODO

#### Route53

DNS

- Domain Name System
- 호스트 이름을 IP로 번역해주는 것 (google.com => 172.217.18.36)
- Domain Registrar - Route53, GoDaddy
- DNS Records - A(ipv4), AAAA(ipv6), CNAME(다른 호스트네임), NS(DNS 주소)
- Zone File
- Name Server
- Top Level Domain : .com, .us, .in
- Second Level Domain - amazon.com, google.com, ...
- Sub Domain - www
- 웹브라우저 -> 웹서버 -> 로컬 DNS -> .com DNS -> example.com DNS
  개요
- 퍼블릭 호스팅 존, 프라이빗 호스팅 존 설정 가능
- 프라이빗 호스팅 존도 퍼블릭 처럼 같은 가격
  TTL
  CNAME vs Alias
- CNAME은 다른 서브도메인을 매핑 가능
- Alias는 aws 의 주소를 매핑 가능 (EC2의 DNS name에는 매핑 안됨)
  라우팅 정책
- 심플
- 가중치
- 지연 시간 기반 (route53에서 미리 측정한 값?)

#### CloudFront

개요

- CDN
- 엣지에 콘텐츠가 캐시된다
- aws의 216개의 엣지로케이션 모두를 사용한다
- DDoS를 막아준다
- Origins (연결 가능한 리소스)
  - S3 bucket
  - Custom Origin (HTTP)
- 프라이빗 VPC에 접속할 수 없음 (ALB를 통해 우회 가능)
  캐싱 및 캐싱 정책
- header
- query string
- cookies
- none, whitelist, include all-except, all
  캐시 무효화
- 백엔드가 변경되도 cloudfront는 알 수 없음
- TTL이 끝나야 백엔드를 다시 치기 때문
- 그래서 캐시 무효화가 필요함
- 근데 무효화를 언제 실행할 것인가 -> 백엔드가 배포되면 수동으로?
  오리진으로서의 ALB
- 프라이빗 VPC에는 Edge Location이 접근할 수 없고 Edge Location의 보안그룹도 열어줘야 함
- 그래서 ALB를 이용해서 EC2는 프라이빗으로 두고 ALB를 연결하게 할 수 있다
  지리적 제한
- 접속 허용 국가, 제한 국가 설정 가능
  Signed URL/쿠키
  고급개념
- 가격
  - price class all 모든 리전을 사용하고 가장 퍼포먼스가 좋지만 비싸다
  - price class 200 200개만 쓰는데 조금 싸다
  - price class 100 100개만 쓰는데 조금 싸다
- 멀티 오리진
- field level encryption
  Real Time Logs
- kinesis datastream을 통해 실시간 로깅을 할 수 있음
- api 요청에 대해 몇%만 로그를 남길지 설정할 수 있음

#### 백엔드는 프라이빗에 두고 프론트만 퍼블릭에 두기
- 프론트는 브라우저 요청이니까 백엔드 주소 접근을 해야할때 못함. 그래서 프록시를 프론트에 두면 서버 to 서버는 가능
- 근데 그래봤자 프록시 주소로 뚫리면 백엔드에 접근 가능한거 아닌가
	- 맞다. 하지만 프론트에서 접근제어를 한번 해준다는게 중요한 장벽임. 이를 이용해 api 주소를 바꿔도 되고 프론트에서 차단해도 됨.
- 그럼 프록시를 하면 단계를 하나 더 거치니까 부하가 더 들 수 있지 않나. 캐싱이라던가 문제가 생길 수 있을 거 같은데
	- 헤더나 캐시나 그냥 쓰루패스 하면 되긴 함
- 백엔드를 프라이빗 파드에 두고 ingress를 공통으로 둬서 프라이빗에 접근하는 방식으로 쓰면 된다

## Storage

#### s3 비용은 어떻게 과금되는가
저장공간 GB 당 $0.023
데이터 송/수신 GB 당 $0.09
토이프로젝트 수준에서는 월 1GB 사용이 거의 안나올거라 없다고 봐도 될 듯

#### glacier
https://bluese05.tistory.com/35
- 데이터 가져오고 검색하는게 좀 한계가 있어서 활용도는 떨어지는 듯
- 저장 비용은 저렴한데 쓰는 비용이 비싸다

#### 메시지 큐

sqs에 실패처리용 큐를 하나 만들어서 거기에 담아서 에러를 확인한다.
메시지큐에서 실패한 것들을 받으면 람다를 실행하게 해서 오류처리 할 수 있다

## 비용 최적화



## Hands-on
#### aws beanstalk eip 없이 접속하기
- vpc 연결 안된다고 떴던 에러 해결하면 될 듯
- 내 vpc 와 비교
- 라우팅 테이블에 igw 가 있는지 없는지가 다르다

여기에 igw 설정을 하지 않고도 사용할 수 있는 방법이 있을까?
지금 만약에 바로 igw를 연결하면 default vpc가 외부와 연결되서 보안이 다 뚫릴 것 같다.
근데 eb를 외부 igw 연결된 것만 생성 가능한 것도 이상하다.
vpc endpoint 라는 것을 이용하면 된다고 하는 것 같다

https://docs.aws.amazon.com/ko_kr/elasticbeanstalk/latest/dg/vpc-vpce.html

기본 요구사항은 vpc가 퍼블릭이면 igw가 연결되어 있어야 하고,
프라이빗이면 NAT 디바이스를 이용하라고 한다.

app-private 에 NAT 가 연결되어 있어서 이걸로 테스트해보면 되겠다.
로드밸런서와 인스턴스 둘 다 private으로? -> 된다

nat를 쓴다는 것 자체가 하나의 EIP 를 쓴다는 것이긴 하다.
NAT 없이 private으로 만들고 load balancer를 연결할 수 있을까?
beanstalk은 정말로 public에 대한 연결을 필수로 요구하는 것인가?
vpc endpoint를 써보자

#### EBS, EFS, FSx
- EBS : 하나의 인스턴스에 연결해서 사용, 단일 AZ에 저장, 볼륨 단위 관리, EFS 보다 빠름, 다른 인스턴스로 이동은 가능
- EFS : 자체적으로 사용 가능, 여러 AZ에 중복 저장, 파일 단위 관리, 자동 확장, NAS 쓰는 느낌
- EC2 생성 시 EBS는 기본으로 연결되고 EFS, FSx는 따로 생성되어있으면 연결 가능하다
- 인스턴스 스토어라는 휘발성 저장소도 있는데 특정 인스턴스 유형으로만 시작할때만 연결할 수 있음
- FSx : EFS 보다 고성능, 다양한 기능을 가진 서비스

다른 스토리지 서비스
- DataSync : 온프레미스에 저장된 데이터를 AWS로 옮겨줌
- Snowball : 초대용량 데이터를 옮길 때 AWS에서 지원해줌

Athena : S3에 저장되어 있는 로그를 쿼리할 수 있는 기능


---
## Test 전략

#### how to test

istio를 쓰면 플로우 모니터링 하긴 용이하다

#### server stress test
- redis i/o test
- go http server
- kubernetes pod
- simple http server stress test

1. find report
2. manual test
   - make test code
     - while
     - concurrent
   - curl
     - `ulimit -n` -> 1024 (default) -> `ulimit -n 10000`
     - `while true; do curl localhost; done`
- it depends on CPU, memory

## 인프라 레퍼런스

#### 당근마켓 당근페이 인프라 구축 이야기

핀테크 기업으로서 보안 등 제약이 있는 상황에서 클라우드 서비스를 이용해야 했음

1. 로그인서비스를 어떻게 구성했는가
   - 계정 별로 환경 분리
   - 로그인 제한 -> 계정 별로 분리되어있지만 로그인은 대표계정에서 한다. cloudfnc와 동일하네
     - 로그인은 security라는 계정이고 이 계정은 로그인만을 위해서 사용하고, 이렇게 로그인하면 dev, sta, prod 계정에 접속이 가능하게 된다. 외부 접근권한이 있는 security가 탈취되어도 dev에 접근 못하게 되면 아무것도 할 수 없다는 식
   - 계정 탈취 시 여파 최소화
2. 서버 접근을 어떻게 할 것인가
   - teleport - ssh 접속 후 행동을 영상으로 녹화해서 보여준다
3. 애플리케이션 구성을 어떻게 할 것인가
   - kubernetes vs ec2
   - 쿠버네티스가 오버 엔지니어링이 아닐까 싶었지만
     같은 회사 다른 서비스에서 사용중이어서 조언을 얻을 수 있었고, 같은 팀의 팀원이 사용 경험이 있어서 충분히 도움을 받을 수 있는 환경이어서 사용하기로 했다
   - alb -> istio 변환 예정
4. 배포 파이프라인 구성을 어떻게 할 것인가
   - eks 에 맞는 도구를 찾으려고 했다
   - 툴에 대한 운영 경험이 있고 Github과 연계가 손쉽게 구성될 수 있는 기술 스택 선택
   - Github Actions, Argocd, Argocd pipeline
   - github 설치형을 n5.4xlarge 에 사용. 디스크 관리만 하면 무리없이 사용하기에 좋았음
5. 관측 시스템을 어떻게 구성할 것인가
   - 컨플라이언스 (보안) 문제로 SaaS 사용이 힘들었음 (Datadog, new relic 등)
   - ElasticStack, Prometheus, Grafana 로 직접 구축
   - FileBeat, Node Exporter 는 DaemonSet으로 올림
   - Prometheus Operator를 이용해 Prometheus를 구성함
   - AWS 리소스는 CloudWatch를 통해 모니터링
     - SNS -> AWS Chatbot을 통해 Slack 으로 발송. (이전에는 람다를 직접 구현했어야했음)
6. 성능 테스트를 어떻게 진행할 것인가
   - locust (kubernetes용인 klocust를 이용)
   - 테스트의 목적
     - 최대 성능을 측정하는 형태는 목적이 불분명
     - 10분 동안의 테스트를 통해 99퍼센타일 응답 시간이 100 ms 이내일 때의 최대 TPS를 구하려고 함 -> 99%가 진행됐을 때의 응답 시간이 100ms ?
     - 파드 하나당 400TPS 라는 수치를 얻게 됨
   - 테스트를 하면서 close_wait 소켓이 쌓이는 현상 발견. undertow를 netty로 변경

https://www.youtube.com/watch?v=8a2-b9X7Xno

#### 당근 채팅 시스템 아키텍처
큰 회사에서도 개발을 하는 인원은 적을 수 있고 최대한 매니지드 서비스를 이용하는 경향이 있다

dynamodb를 쓰면서 에러는 거의 안나서 안정적이었다
근데 쿼리를 잘 쓰기 어렵고 인덱스를 건 item만 가져올 수 있어서 인덱스를 잘 두어야하기 때문에 설계에 대해서 고민이 많이 필요함, Full scan은 안해야한다
채팅방 하나를 partition하나 정의
sort key는 message의 id로 설정

redis cluster로 stateless하게 웹소켓용으로 썼고 좋아보임


#### 람다를 이용한 아키텍처 모범 사례

> 서버 기반 아키텍처 모범 사례가 있습니다.(단일 장애 지점 제거, 배포 전 변경 사항 테스트, 중요한 데이터 암호화 등)
> - https://dc2348.tistory.com/6#:~:text=%EC%84%9C%EB%B2%84%20%EA%B8%B0%EB%B0%98%20%EC%95%84%ED%82%A4%ED%85%8D%EC%B2%98%20%EB%AA%A8%EB%B2%94%20%EC%82%AC%EB%A🙋‍♂️1%80%EA%B0%80%20%EC%9E%88%EC%8A%B5%EB%8B%88%EB%8B%A4.(%EB%8B%A8%EC%9D%BC%20%EC%9E%A5%EC%95%A0%20%EC%A7%80%EC%A0%90%20%EC%A0%9C%EA%B1%B0%2C%20%EB%B0%B0%ED%8F%AC%20%EC%A0%84%20%EB%B3%80%EA%B2%BD%20%EC%82%AC%ED%95%AD%20%ED%85%8C%EC%8A%A4%ED%8A%B8%2C%20%EC%A4%91%EC%9A%94%ED%95%9C%20%EB%8D%B0%EC%9D%B4%ED%84%B0%20%EC%95%94%ED%98%B8%ED%99%94%20%EB%93%B1)

- 단순한 동작을 여러겹으로 겹치면 깔끔하고 보기도 좋지 않을까?
- 유닉스의 파이프라인처럼 api를 파이프라이닝 해서 원하는 값을 만들어도 괜찮을까
	- 함수형 프로그래밍을 이용해서 파이프라이닝 형태로 만들어주는 api를 만들어서 api로 api를 불러서 파이프라이닝 하는 것.


#### 시퀀스

어두운 도서관 입구에서 시작해서
가장 중심인 곳은 가장 밝은 판테온 형태의 밝은 전시관이 있다

[[2022-05-01#빨강 - 핑크 - 보라]]

#### 패턴화

가드레일을 만들되 자유도를 느낄 수 있도록

- 젤다의전설
- 오픈형월드게임


## infra purple

#### AWS
- iam 역할과 정책 비교
	- 정책은 사용자, 역할, 그룹에 할당하는 실제 규칙
- irsa
	- IAM Roles for Service Accounts
* subnet, route table
	* route table에 변경할 서브넷이 aws에는 만들어져있고, 이를 테라폼으로 안가져와서 이걸 가져와서 route table에 적용할지, 바로 그냥 스트링으로 입력할지?
* 스테이징 서버 subnet 끼리 연결해줄 수 있도록 연결
* terraform import 로 aws에서 땡겨올 수 있다.
	* terraform으로 이름만 만들어서 import 하고 내용 입력해서 plan해서 쓸 수 있다.
	* plan 해서 aws랑 sync하고 원하는 상태로 변경.
	* 각 폴더가 루트라서 data.terraform_remote_import 써서 output 만들어서 데이터 받아온다.
		* 루트끼리 데이터 교환을 바로 못하나? 모듈에서는 됐던것 같은데
* AZ존 a, c에 비해 b, d가 잘 안되는 이슈가 있다.
	* 주로 a를 쓰고 c는 eks 하면서 조금씩 추가하고 있다.
* eks subnet 자동으로 만들어진 것들
	* 통신을 위한 포트가 랜덤으로 열려있음
	* nlb client는 0.0.0.0으로 열려있고 health는 특정 서브넷마다 할당 되있다. 왜그렇지?
		* 임의 설정 가능한지 어노테이션 확인
* NLB
	* 웹소켓 등 다른 프로토콜 쓸 수 있다
	* 빠르다
	* 바이패스로 지나가는 느낌이라 시큐리티 그룹으로 설정 못해준다
* 인그레스 컨트롤러
	* class로 인그레스 어떤거 쓸지 선택, 디폴트 elb, nlb는 선택 필요
	* stable/nginx-ingress가 만료되서 새로 업데이트 해야한다
	* EKS 업데이트 시 인스턴스가 재생성 해야되서 elb에서 다시 수동으로 인스턴스를 잡아줘야하는 이슈가 있다
		* eks internal로 직접 만들어서 수동 설정하는게 있다
* kubectx 로 컨텍스트 설정
* elb - nlb 일 필요 없다
* ldap, saml #infra
	* aws login 등 할 때 마이크로소프트 saml 이용해서 중앙에서 권한 제어한다.
* browser에서
	* response-header에 content-security-policy로 컨텐츠 http 제한, https는 허용하는 식으로
* 새로운 k8s 리소스 생성하기
	* 1. helm create 하고 운영서버 데이터 적당히 옮긴다
	* 2. argocd 웹 들어가서 앱 생성
* NLB -> ALB
	* 주소 앞에 www를 붙이는 처리를 기존에는 apache 웹서버를 이용해서 했었는데, ALB에서 리다이렉트 처리가 가능해서 ALB를 사용하려 한다.
		* 관리포인트가 줄어든다
	* 문제는 ALB의 IP 주소가 한번씩 바뀌어서 NLB가 ALB를 못바라본다.
	* 그래서 람다를 이용해 NLB가 ALB를 찾을 수 있게 해주고 있다.
- 캐시
	- 캐시 전체 페이지 하고 있는데 비회원,회원 구분된 페이지에서 비회원화면이 캐시되있으면 회원이 접속해도 캐시된 화면 출력되는데 그래서 새로운 구분값이 추가되면 캐시페이지도 구분해줘야한다.
- /var/log/mesages에 리눅스의 기본적인 로그가 남고 어떤 프로세스가 죽었는지 확인됨
- 인프라 모니터링 + APM 으로 요청 검사
- 빈스톡의 nginx 기본 설정이 잘 막혀있도록 설정되어있음
- EB Incorrect application version found on all instances. Expected version 에러
	- 인스턴스 1개면 EC2 리부팅 해주면 다시 됨
- RDS 디비 접속
	- 서브넷이 private용으로 돼있는데 security group 만 풀어주면 접속이 되나? 아니면 서브넷도 풀어줘야 하나?
	- 서브넷이 nat 만 열려있어서 그렇다. igw 연결 시켜줘야 했음.
	- 근데 db-public을 만드는 방향으로 가야함
- IAM
	- IAM 적용에는 시간이 걸린다 #infra 

#### 인프라
* eks를 주로 쓰는데 소문자로 아이디 랜덤 생성된다
	* 대문자는 임의 생성 된 서비스
* jgroups 포트 열려있고, 전체 서브넷에 열려있는데 일부만 열리게 서브넷 변경하는 작업 한다.
	* hybris 세션 공유 편하게 해주는 프로토콜
* aws-vault 에서 프로필 설정하고
	* aws-vault exec fnckop --no-session -- terraform init
	* 이렇게 해서 로컬에 credential 안남기고 쓸 수 있다.
	* 인프라 명령어 앞에 대부분 이걸 붙이고 써서 보안 신경쓴다.
* IDC랑 통신하려고 라우트 테이블에 데이터가 많다
* 스테이징 서버 ec2로 따로 만들어서 쓰는게 있다
* 172.28.x.x 에 주로 할당돼있다
* 도메인 접속 안된다
	* route53에서 도메인 확인 - 내부 도메인 확인
	* 로드밸런서 확인 - 서비스 상태 이상
		* elb 인바운드 조건 잘못 바꿈 ELB
* imageproxy github util 사용
	* 옵션 설정해서 orientation 없애는 좋은 옵션 찾아보기
	* quality: q95가 default / q만 설정하면 안 없어짐 / q95하면 없어짐 O
		* jpg(jpeg) only 라고 한다
	* rectangle crop
	* smart crop
	* size and cropping: width X height 설정 0x0으로 하면 안없어짐
	* rotation and flip: r360 하면 옵션 날아감
	* format
	* signature
* ie에서 원본이미지를 보고 돌아가있는 이미지가 뜬다
	* orientation 90CW
* exiftool
* -admode?-
	* 광고 띄우는 게 리소스를 많이 먹어서 리소스 많이 먹을 때 기능을 꺼두고 캐 시를 이용하게 하여 비상상황 대응한다.
- dbsafer 접속 시 로그가 남고 사유를 매달 작성해야함
- db가 3번 나감
- keyv-cronjob
	- 레디스에 쓸데없는 거 쌓인 거 지워주는 크론
	- 무슨 라이브러리 쓰는게 있는데 그거때문에 데이터가 계속 쌓여서 메모리를 많이 차지해서 임시로 지워주게 처리함
	- 그 라이브러리가 keyv 일 수 있음
- 디비는 메모리많은걸 써서 캐시 잘 되게 함. 조인할때도 그렇고 메모리에 적재할때 부족하면 느려져서 많으면 좋음

- 쿠버네티스
	- 인그레스로 연결 접속 허용하는 사람 설정
	- 인그레스 여러 개 사용하면서 적합한 것 사용
- cdn -> cache
	- cdn을 둬서 사용자가 많아져도 부하를 줄일 수 있다
	- 헤더를 한줄로 만들어서 람다로 분해해서 cdn에서 인식하게 한다
	- 조작을 방지하기 위해
- 디비는 테라폼으로 같이 묶여있으면 지울때 날라가면 크리티컬
	- 그냥 테라폼코드를 지우면 삭제하는 동작을 해서 따로 안보게 하는 설정을 해줘야 함
- blue, green은 statefulset 으로 되있는데 다른건 뭘로 되어있는지? <-> deployment
	- deployment 대신 쓰는건데
	- service를 다른걸 쓴다
	- 파드가 죽다 살아나도 그 파드 그대로 사용된다
- ec2에 설치된 오라클은 플러그인같은걸 쓰고 있었는데 RDS에서는 못써서, 근데 개선할 예정
- lb controller
	- ELB, NLB 를 쿠버네티스가 관리할 수 있게 해주는 컨트롤러
	- ingress controller가 예전버전인데 이걸 써야 nlb - ingress 연결이 된다?
	- https://docs.aws.amazon.com/ko_kr/eks/latest/userguide/alb-ingress.html
- CLB에 비해 NLB 의 달라진 점은 어떤게 있지
- 2023으로 만든거에 helm으로 만든거는 eks 위에서 안뜨나?
	- argo를 먼저 띄워놓고 그걸로 띄우나? <-> 모니터링 같은 시스템 쪽은 argo로 배포 안해도 될텐데
	- helm 자체가 eks 위에서 실행되긴 해야하는데
	- https://sineui.home.blog/2020/02/29/aws-eks-clb-alb%EB%A1%9C-%EC%9D%B4%EC%A0%84%ED%95%98%EA%B8%B0-1-%EB%B0%B0%EA%B2%BD/
- 버전을 variable로 다 빼도 될까?
	- 차트별로 버전 확인하려면 어떤 리소스인지 봐야되서 왔다갔다 하기 번거로울 수 있다
- locals랑 variables랑 뭐가 다르지
	- locals 는 상수
	- variables 는 terrafrom 명령어 칠 때 사용자가 변수 주입 가능
	- output 은 모듈 외부에서 값 받아쓸 때 사용 가능

#### 시스템 버전 업데이트 어떻게 할 것인가
#infra 
ec2, rds 업데이트
stg-eks 는 terraform
rds 는 aws console에서 수정 눌러서 업데이트
- 블루/그린 배포 추가된듯?
- mysql 5.6 -> 8로 업데이트 시 인스턴스 변경 필요한데 어떻게 하면 사이드이펙이 적을까

500에러
ALB에서 500 에러가 발생 가능하다
ELB는 가지고 있는 큐가 1024개 제한이 있다

#### EC2 OS 패치
- devops, sta running 으로 검색
- 인스턴스 백업
	- 이미지 및 템플릿 - 이미지 생성 = 스냅샷 생성
	- 이미지 이름은 인스턴스 이름 + BACKUP-날짜
	- 운영에서는 재부팅 안 함을 활성화
	- AMI 에 생성됨, 볼륨 생성됨, 스냅샷 생성됨
- 시연은 JUMPSERVER를 이용해서 접속해서 했음 
	- (근데 끊어져서 서버가 뻑난적이 있음. 접속이 끊어지면 안됨)
- os 확인 - centos
- sudo yum update -x docker* (docker 관련 리소스는 업데이트 안함)
	- docker는 업데이트를 안했는데도 도커가 재시작 되는 경우가 있음
	- 운영에서는 해당 인스턴스를 LB에서 빼주는게 안전
	- 도커는 업데이트 해도 되는데 파라미터 수정해줘야 함
- 리눅스 재시작
	- sudo shutdown -r now
- 패치 확인
	- last reboot
	- version 이 다르게 표시된 걸로 확인
- 도커 컨테이너 확인해서 실행 안되어있으면 실행
- /usr/lib/systemd/system/docker.service
	- ExecStart=/usr/bin/dockerd 이 줄에 -H 옵션이 붙어있다면
	- 뒤에 -H 붙이지 않는 걸로 수정해줘야 함
	- -H fd:// --containerd=/run/containerd/containerd.sock
- 수정파일 적용
	- sudo systemctl daemon-reload

#### 팁
* 테라폼
	* 버전 업데이트에 따른 수정사항이 생기면 내가 바꾼 거랑 섞여서 보기 힘들다
* 운영에서는 에러 뜨면 바로 반응 오는게 맞다
* monorepo with yarn workspace
	* 같은 프로젝트 안에 다른 서비스끼리 참조하면 임포트를 해줘야하나?
- 장애 : 서비스가 의도한 대로 동작하지 않는 모든 것
- 장애감지 - telegram 으로 alert megazone과 구축

#### 점프서버
jumpserver 안쓰면 다른 ssh 툴로 접속해야 하나?
docker 업데이트 후 수정해야하는 것과 아닌 것의 차이는?
dockerfile은 어디에 있을까?

- 서버 접근 제어 솔루션
- 점프서버를 aws2020에 설치하여 사용
- 누가 언제 접속하고 어떤걸 했는지 로깅
- 동영상으로도 저장

#### argocd
처음 깔면 레포지토리 등록
gitlab에서 repository > deploy token 에서 토큰 생성 후에 등록
argocd에서 destination 추가

a 레코드로 하면 한번에 아이피를 찌르는데
cname 을 거치면 한번 더 쳐야 되서 a 레코드가 낫다

argocd에서 kubernetes namespace를 바꿀 때 ingress가 안지워지면 새로운 ingress가 안뜬다. 자동으로 안됨. service나 deployment도 안지워지고 새로운게 뜸

#### 키네시스 로컬 테스트
- docker-compose 실행
- stream 생성
- 큐에 넣기
- 이터레이터 조회
	- 이터레이터로 레코드 조회
- 레코드 데이터 base64 디코딩
- 이터레이터 유효기간 때문에 처음에만 조회가 된다
- 이터레이터를 새로 받으면 ~ 된다
- 이터레이터를 먼저 환경변수에 세팅하고, 값을 넣으면 그 이터레이터로 조회가능

로컬 키네시스 테스트
- 이터레이터 하나 확인 (source get_records.sh 하면 환경변수에 저장 가능)
	- 키네시스로 전송
	- 레코드 확인 (레코드가 배열로 여러개 있음)
	- base64 디코딩
	- json 형식으로 변환
stderr, stdout 일 때 처리를 다르게 해줘야 하나..
#infra 

---

#### EKS migration
- route 53 연결 해줬는데 인증서가 kolonmall 이 없는걸로 연결되서 400으로 에러남
	- 인증서 바꿔주면 시간 지나면 적용 됨. 캐시 남아있을 수 있음
- ingress에 nodeSelector가 manage로 되어있던데 eks 만들때는 manage로 tag 걸어논게 없던데 이상없이 잘 떴음. manage는 기본으로 생성되는건가 아니면 이름 없으면 그냥 아무거나 붙는건가?
- kop-api 띄우다가 image 없다고 에러 뜸
	- ecr에 lifecycle policy에 50개까지만 저장한다고 설정되어있음
- kop-web, kop-hybris beta 는 kop30-frontend 에서 ingress를 띄워서 연결해서 쓰고 있음
- external dns를 helm으로 띄워서 팟이 인터벌 간격마다 확인하면서 dns 할당하는 역할을 함
	- 주소 매핑할때는 kubernetes 에 어노테이션 달아주면 되는데, ingress에 hosts 등록되어있어도 되는 거 같다
- 레디스 elasticache 버전이랑 클라이언트 버전 맞춰주기
- 디비나 레디스같은 건 인바운드 열어줘야 할 수 있으니 확인
- 하이브리스도 레디스에 로그인 세션 저장해서 사용중
- aws cni 
	- container network interface
	- eks 가 아닌 기본 쿠버네티스를 띄울 때는 calico 등을 썼었는데 그것의 aws 버전
- 모니터링 테라폼 켤 때 aws cni 에서 ip 할당 안되는 에러 발생
	- 인스턴스 마다 할당 가능한 ip 제한이 있다 - 근데 xlarge 정도면 충분한듯
	- aws cni 설정 중에 minimum ip 관련 설정이 있다
	- aws cni 설정을 지우고 띄워보니 뜬다
	- warm 어쩌고 설정이 어떤 건지 확인
	- 해당 ip 설정 어떻게 하면 좋을지 확인
- aws eks cni
	- 이 설정이 eks 설정 전체에 되는거라 minumum 설정 때문에 전체 ip가 부족했을 수 있을까?
	- warm ip
	- warm prefix target
		- 이걸 4로 했을 때의 의미는?
		- 이거 말고 다른 설정이 보통 안내되긴 하는데 잘 설정한거맞나?
		- ENABLE_PREFIX_DELEGATION 이 설정은 없어도 되나?
	- minimum ip target
		- 노드가 처음 나타날 때 최소 IP 할당 개수
	- l-ipamd
	- c6i.xlarge 58 - eni max pods
	- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html
	- eni 할당 모드에 secondary ip mode와 prefix 모드가 있다
		- https://www.eksworkshop.com/docs/networking/prefix/
		- https://dobby-isfree.tistory.com/201
		- secondary ip mode가 디폴트인데
		- prefix 모드가 새로 나왔고 aws에서 권장하는 옵션
		- prefix 모드로 하면 ip 할당에 api 호출이 필요없이 빠르게 된다고 한다.
- https://aws.amazon.com/ko/about-aws/whats-new/2022/12/amazon-s3-automatically-enable-block-public-access-disable-access-control-lists-buckets-april-2023/
	- s3 정책 수정되어서 최근 s3 버킷은 생성 시 ownership 유형 설정 추가 필요
- loki 설치하니까 너무 팟이 많아서 인스턴스가 더 떠서 다 필요한 건지 확인
	- 레플리카 줄여서 띄움
- 그라파나에서 로키 수동 등록
- 그라파나 ldap 로그인 다 허용되서 제한 필요
- 2023 만들면서 서브넷 2개 새로 만듦
	- lb용으로 서브넷 따로 따져있음
- 스테이지는 스팟인스턴스 사용
- eks_manage_user 로 하면 생성할때만 설정가능해서 role로 관리하는게 나을수도
- proxy_protocol_v2 -> 클라이언트 ip 전달을 위해 헤더에 값 넣어주기 위한 설정 (https://purpleio.atlassian.net/wiki/spaces/PURPLEIO/pages/168067247/AWS+ELB+ALB+NLB+CLB+nginx+ingress+EC2)
	- nlb 는 ppv2 지원
	- alb 는 x-forwarded-for 헤더에 기본 지원
	- nlb 에 annotation 설정 해주면 됨
	- configMap 에도 설정
	- 타겟 그룹에 preserve client ip address 값에 따라
		- sg에 클라이언트 ip 를 열어줘야 할 수 있음
- ingress 3개 사용중
	- internal
	- external
	- admin
- 버전 확인해서 업데이트 필요
	- eks
	- nginx
	- autoscaler
	- terraform
	- lb controller
- 설치 순서
	1. argo, ingress, prometheus, kop 리소스, 모니터링 
	2. kop 리소스 -> hasura, admin-api, api, cms, web,
		- argo가 ingress-internal 에 설치되니까
		- ingress-internal 먼저 설치하고 argo 설치
			- depends_on
		- eks cluster 8분 30초 
		- ingress 생성 시 lb 이름 32글자 넘으면 안됨
		- argocd
			- repository 연결 수동


# Container

#### docker strength
- isolation process
- no dependency
- portable
- light-weight

#### Docker image vs compose
- image vs volume
    - test with volume, deploy with image

#### docker logs
- make stdout
  - `echo "test" >> /proc/1/fd/1`
- `--log-opt`
  - `max-size`
  - `max-file`

Fluentd와 Eleasticsearch를 이용해서 로그 수집 및 검색

표준출력(stdout)으로 로그를 출력하도록 두고, 이를 수집하도록 한다.

nginx는 stdout으로 출력되도록 설정이 필요하다
- 1.19.8 버전을 쓰는 지금은 stdout으로 출력되도록 설정되어있다.

#### container
libcontainer 개발로 kernel에서 namespaces, cgroups 등을 직접 실행
LXC -> runC 컨테이너 런타임 변경. OCI 준수
그 외 rkt, cri-o 등이 있음

LXC는 다른 호스트에서 실행했을 때 설정 차이로 동일하게 돌아가지 않는 경우가
있었다고 한다.
도커도 버전 다르면 안돌아간다.

Container 구동 원리
- `chroot` - 입력받은 디렉토리를 루트로 하여 격리된 환경을 만들어준다
- cgroups - 시스템 리소스를 격리할 수 있다(cpu, memory, network, disk)
- overlayFS - 프로세스 간 파일 시스템 분리
    - image layer + container layer(컨테이너 안에서 수정되는 파일들)
- namespace - `unshare` 프로세스 간 시스템 자원들을 격리하는 기능
    - cgroup - `-C`
    - user - `-U`
    - mnt - `-m`
    - ipc - `-i` 프로세스 간 통신. 같은 네임스페이스 안에 있어야 통신 가능
    - pid - `-p` 컨테이너 안에서는 프로세스 번호를 새롭게 받는다
    - uts - `-u` hostname 격리
    - net - `ip netns add <ns name>` 네트워크 규칙들을 새롭게 받는다
- https://speakerdeck.com/devinjeon/containerbuteo-dasi-salpyeoboneun-kubernetes-pod-dongjag-weonri?slide=29

네임스페이스와 컨테이너, 네트워크까지 잘 정리된 링크
- https://www.44bits.io/ko/keyword/linux-namespace

#### Docker의 위기?
- container is light-weight and portable more than virtual machine image
- but it can same work that PC's work
- Can exist more than light-weight task from docker?

- OCI(Open Container Initiative)
- Container Runtime
- Image Download -> Extract Image -> Execute Container
- Container has cgroups, namespace, networking
- alternative to Buildah, skopeo, podman
  - docker is one big process. It can make single point of failure.
  - divide docker position by 3.

#### Dockerfile
- 바이너리를 도커파일에서 받을 때 체크섬을 검증하는 내용을 적으면 이미지의 신뢰성이 올라간다
- 루트 대신 사용자 추가하는 내용을 디폴트로 한다
    - `RUN useradd sam`
    - `USER sam`
    - 간단하다
- docker.sock은 호스트의 도커 컨테이너 관리를 장악할 수 있다
- dockerfile에 locale, time 등 설정 해두는게 좋지 않을까

#### Dockerfile
- 의존성 설치 등 패키지에서 잘 변하지 않는 건 하나의 명령어로 묶어서 단일 레이어로 처리하는게 좋다
- 묶을 때는 클린 등 작업파일을 지우는 것도 같이 할 수 있으면 좋다
- 레이어가 적을수록 이미지의 크기가 작아진다

#### docker compose에서 빌드 단계의 이미지를 쓸 수 있을까
Dockerfile은 멀티 빌드로 해놓고 배포시에는 마지막 빌드 이미지를 쓰지만
개발 시에는 빌드한 것으로 쓰고 싶은데
```
build
  context: ./
  target: build
```
build에 target으로 이름 맞춰주면 된다.

#### docker-compose를 이용해 이미지를 바로 배포하는 것과 Dockerfile을 쓰는 것
dockerfile 없이 이미지로만 할 때의 문제점?
- 어떤 것을 바꿨는지 추적하기 힘들다
- 설치파일들 찾기 힘들다
- docker layer와 image size를 줄일수록 배포가 빨라지는 도커의 장점을 이용못한다.

dockerfile로 하면 쿠버네티스 사용 시 이미지 빌드를 또 해줘야 하잖아?
이미지로 올리는 경우는 왜 이미지로 올리는거지?

볼륨을 해도 커밋 시 볼륨된 내용은 적용 안되고, 기존 이미지가 갖고 있던대로 된다

dockerfile에서 copy를 한 폴더를 외부에서 수정 후 내부에 들어가면 수정되어 있나?
- No

build - docker file to image
docker-compose up 을 하면 이미지를 새로 부른다? volume

dockerfile -> image -> pods
build -> push -> kubernetes apply(set image)

개발환경에서는 볼륨을 해서 compose로 개발하고
배포 시에는 Dockerfile을 이미지화해서 배포한다
개발디렉토리는 Dockerfile에도 COPY에 있어야하고, compose에도 볼륨을 한다.
개발환경에서 쓰는 이미지는 배포 시 쓰는 이미지와 같은 것을 사용한다.
이미지 빌드는 CD pipeline을 통해서 한다. 이미지 혼동을 막기 위해
- [x] 이미지를 기반으로 작업을 하면 이미지가 업데이트 되었는데 이전 버전으로 작업하던 사람들은? ✅ 2026-06-29
- [x] 최초 작업 시 이미지가 없어서 compose를 실행 못시키니, 빌드 파이프라인을 먼저 만든다? ✅ 2026-06-23

내가 원하는게 디렉토리 전체를 덮어쓰는게 아니라 일부만 수정하는 거라서 좀 꼬였다
- [x] 일일이 COPY를 해야 하나? compose에서는 어떻게? ✅ 2026-06-23

```
Dockerfile
COPY /app /app

---

docker-compose.yml
volume: /app:/app
```
app 폴더의 내용을 수정 후 docker build나 compose up을 하면 동일한 상태가 된다.

서버 설치: vagrant up (git pull -> [docker-compose up or kubectl apply])
서버 수정: git pull -> docker-compose up -> 수정 -> 테스트 -> git push -> 서버 적용

서버 개발: git pull -> docker-compose up -> 수정 -> 테스트 -> git push
서버 업데이트: git pull -> docker-compose up

실서버에서도 볼륨으로 돌릴까? 순수 이미지로만 돌릴까?
실서버에서도 수정을 하고 싶은데 다른 회사들은 어떻게 하지? 실서버는 안건드리는게
좋으려나?
그러면 compose.yml을 두개를 만들어야 하나
실서버에서도 그냥 볼륨을 하면 어떨까?

실서버에서 수정을 하는게 편하지만 절대로 하면 안된다고 권고한다
번거롭더라도 재빌드 재배포를 하라고 한다
그렇다면 핫픽스를 최대한 빨리 배포할 수 있도록 해야 하는데
쿠버네티스에는 명령어 하나로 되돌릴 수 있다
깃헙 액션으로 바로 되돌릴 수 있어야 한다
핫픽스 or 롤백

배포는 ansible로 github action 하면 되겠다
근데 ansible로 하면 서버 private key가 필요한게 번거롭다
그렇다고 vault서버에서 가져오는 것도 private key를 관리해야되서 번거롭다
보안은 번거롭지만 해야되긴 한다

#### 배포 뼈대 만들기
kubernetes 버전
docker image 버전

최소 docker image로 빌드하고, 여유가 있으면 kubernetes를 이용
CI로 간단 검증
CD는 ansible 또는 argoCD
핫픽스룰을 따로 만들어 둔다.
push를 하면 검증을 한다
1. commit, 2. merge, 3. hotfix

- [x] 빌드 요청은 어떻게? ✅ 2026-06-23
- [x] 버저닝은 어떻게? ✅ 2026-06-23

#### docker image
alpine, stretch, slim, buster
buster, stretch는 debian용
alpine은 alpine linux로 만든 것
slim은 그 이미지를 실행하기 위한 최소한의 설치파일만 있는 것

근데 slim보다 alpine이 더 이미지 크기는 작다?

#### docker compose execute bash
- `entrypoint: /bin/bash` failed
- `tty:true; stdin_open:true` success
- `docker-compose run app bash` success

#### docker cmd vs entrypoint
커맨드 툴을 도커명령어에서 바로 실행하려고 하면
CMD로 하면 안되고 ENTRYPOINT로 하면 된다
`docker run hanspell-cli -h`

대신 ENTRYPOINT를 쓰면 -it /bin/sh 는 인식을 못한다

#### docker 간 통신
- compose 에서 네트워크 명시적으로 설정해줘서 compose에 설정한 이름으로 통신하면 된다고 한다
- --network host 를 써도 된다고 한다
- docker buildx build --network host --platform linux/arm64 -t goodby .
- https://marshallku.com/dev/deploy-rust-with-docker

# Kubernetes
A person has a very small component, and it composes of one architecture.
the kuberetes seem to be this.
and I want to make software like this architecture.
strong small component to flexible architecture.
kubernetes makes easy to a devops works
about deploy, scaling, update, healthcheck, orchestration
but devops works is not clear.

- `kubectl run curl --image=radial/busyboxplus:curl -i --tty`
- pods cluster inside curl pod

keep focusing only bisuness logic
- 1. monitoring - feedback - update logic
- 2. data management
- production deploy behavior make easy
  - update and rollback
  - scale up and down

https://github.com/dennyzhang/cheatsheet-kubernetes-A4/blob/master/README.org
- ClusterIP vs NodePort vs Ingress
- service account?
- cluster role?
- cluster? - node
- daemon set?
  - it makes every node to make pods
  - example: every node can have logstash

#### resource
- pods
- replicaset
- deployment
- service

컨테이너 리소스
- pod, deployment

보안 리소스
- rolebinding

설정 리소스
- configmap

#### api
- master
    - kube-apiserver
    - kube-scheduler
    - kube-controller
    - kubelet
    - kube-proxy
    - etcd
- node
    - kubelet
    - kube-proxy

#### 쿠버네티스는 os와 클라우드를 추상화할 수 있나?
서비스의 장애가 os에 영향을 미쳐도 서비스를 격리하면 문제가 해결될 수 있나?
그렇다면 '쿠버네티스', '마이크로서비스', '데이터'가 소프트웨어의 큰 줄기가 될 수 있다
원래는 인프라, 서비스, 데이터인 것을 쿠버네티스가 인프라를 완전 대체?

#### kubernetes volume
특정 노드의 폴더를 사용할 때는 hostPath를 사용할 수 있다.
근데 노드 상관 없이 폴더를 써야하는 경우가 대부분일 것이다

#### 쿠버네티스 네트워크의 이해
팟들끼리의 통신은 veth 을 통해서 하게 된다 eth0 -> docker0 -> veth0
그리고 eth0이 어떤 veth0과 연결되어 있는지 라우팅 테이블이 존재한다
하지만 팟은 언제든 사라졌다가 다시 생겨날 수 있어서 이를 추상화하는 레이어가 하나 필요하고 이것을 service로 만들었다
(IP 네트워크는 보통 자신의 host에서 목적지를 찾지 못하면 상위 게이트웨이로 전달하도록 동작)
service는 리눅스 커널 기능인 netfilter와 iptables를 이용한다
kube-proxy라는 녀석도 같이 동작에 관여하는데 얘는 netfilter에 규칙을 수정하는 역할만 하고 실제 동작은 netfilter에서 이루어진다
클러스터 외부에서 트래픽을 내부로 전달하고 싶다면 로드밸런서를 이용한다
외부에서 요청이 오면 NodePort를 거쳐서 내부 Node의 ip를 찾게 되고 이것이 다시 netfilter를 거쳐서 팟을 찾을 수 있게 된다
하지만 NodePort를 확장한 LoadBalancer Service도 제약사항이 있는데 한개의 로드밸런서가 여러 서비스를 연결하지 못한다는 점이다.
그래서 ingress가 나왔다
ingress는 그래서 한개의 로드밸런서로 여러 서비스를 유연하게 설정할 수 있게 해준다
ingress는 ingress-controller가 동작하게 해야하고, 각 클라우드 플랫폼 마다 ingress-controller 구현체가 있다

#### kubernetes toleration, taint
- taint
	- 노드에 설정
	- 팟이 할당 안되도록 하는 설정
	- 이름을 명시적으로 설정. (ex: system, normal, large)
	- tolerations와 함께 써서 특정 노드에만 뜨게 하기 위해 사용
- tolerations
	- 팟에 설정
	- key, operator, value, effect 를 taint에 설정된 것과 같게 입력해주면
	- taint가 설정 되어 있어도 할당 되게 해줌
	- 만약 해당 taint값이 없으면 생성이 실패되나?
	- node selector와는 어떤 관계지
	- node affinity도 있음

#### deploy
- 배포와 릴리즈를 분리
  쿠버네티스에 apply를 해도 실제 서버에 바로 적용되는게 아니라 서비스 메시에서
  릴리즈를 관리 -> istio를 이용
- 서비스 키고 시간이 지나면 api 접속이 안됨
- istio, monitoring, argocd 켜놨는데 어디가 리소스 많이 먹는지 알고 싶다

#### deployment kill
deployment 정지시키려면 scale --replicas=0 으로 해야되나보다
- pod을 삭제하는 건 kill로 한다

#### kubernetes test
- local test, production build pipeline
- local test with only dockerfile
- local test with same with production
- In msa. need kubernetes?
- In msa. github repo is seperated?
- developer can build docker image?
- how to provide docker image to developer?
- when developer push updated source. pipeline is
    - kubernetes apply?
- build with tags?
    - git tag 1.0.0
    - git push origin --tags
- hpa
- service
- minikube

#### 쿠버네티스 클러스터 중에 마스터가 자원을 많이 쓰나, 노드가 많이쓰나?
master
- api server, etcd 등 기본적으로 자원을 많이 사용한다.

서비스가 빡세게 돌면 노드가 많이쓰나?

쿠버네티스 로그 서비스 추가해서
노드 하나를 일부러 끄면 로그 잘 남는지 확인하고
죽은 서버를 살릴 수 있을지 확인

ram 1기가 서버에 ram 0.5를 쓰는 서비스를 6개를 레플리카하면 동작하나?
- 자원 한도 넘어가면 파드를 안 만든다.

글러스터fs 와 db 레플리케이션을
쿠버네티스에서 편하게 할 수 있는 방법이 있나?

클러스터를 한번씩 껐다 켜서 리프레시 했을때 안좋은점이 있을까?
없다면 접속자 적은 시간을 뽑아서 한 서버씩 재부팅 해줘야겠다
페일오버 테스트도 되고, os도 리프레시 되지 않을까

걱정되는 점은 한쪽 노드에 팟들이 몰려있다가 다시 돌아갈 때 과부하 걸리지 않을지

#### 쿠버네티스는 어떻게 복잡성을 관리하는가
- ingress -> service -> deployment 식의 계층적 추상화
- namespace 격리
- controller pattern - 이건 좀 더 찾아보자
	- 각 리소스별 전용 컨트롤러가 상태 관리
	- 단일 책임 원칙으로 복잡성 분산
	- Reconciliation Loop로 일관된 동작 보장
- Operator pattern
	- 도메인 특화 로직을 CRD로 추상화
	- 인간의 운영 지식을 코드로 전환
- 그치만 쿠버네티스도 한계가 있다
	- 노드 수 제한도 있고
	- API 서버가 초당 수천개 요청에서 성능 저하하는 처리량 한계도 있다
	- 컨트롤 플레인은 사용량이 선형적으로 증가할 수 밖에 없다
- 또한 복잡성의 새로운 차원이 있다
	- 네트워킹 오버헤드 (CNI 성능 이슈)
	- 스토리지 관리 복잡성 증가
	- 보안 정책의 기하급수적 복잡성
	- 디버깅과 트러블슈팅의 어려움
- 그래서 클러스터를 분리해야한다
	- 팀별 / 환경별
	- 그러면 분리된 클러스터도 관리를 쉽게 할 수 있어야 한다
	- 하나의 클러스터로 다 하려고 하는건 확장적이지 못하다
- 하나의 클러스터를 잘 관리할 수 있으면 멀티 클러스터도 관리할 수 있다

#### 쿠버네티스 멀티 클러스터 그 이후
- 클러스터간 관리를 하는 중앙 관리가 필요할 것 같다
- 중앙 클러스터가 있고
- 도메인별 클러스터를 따로 만든다
- 도메인별 클러스터에는 최대한 공용 인프라를 안쓰고
- 중앙 클러스터에서 관리할 수 있도록 한다


#### StatefulSet <-> deployment
- deployment 대신 쓰는건데
- service를 다른걸 쓴다
- 파드가 죽다 살아나도 그 파드 그대로 사용된다
![](Pasted%20image%2020260410105910.png)

#### docker kubernetes istio
| docker   | kubernetes                        | istio                        |
| -------- | ---------------------             | ---------------------------  |
| 이식성   | 배포 (단일 배포점, 롤링 업데이트) | 서비스 메시                  |
| 고립성   | 로드 밸런싱                       | 어플리케이션 api 마다 프록시 |
| 가벼움   | 서비스 디스커버리                 | 서킷 브레이킹                |
| 헬스체크 | 스케일링                          | 카오스 테스트                |
| 페일오버 | 고가용성 확보(3 node)             |                              |
|          | 확장 시 서버 셋팅 자동화          |                              |
|          |                                   |                              |

롤백, 자원관리, 모니터링, 시크릿 관리

## Network Resource
#### nginx vs istio
- service -> Ingress
- istio Gateway -> Virtual Service -> Destination Rule

트래픽을 한 곳에서 다 처리하느냐, 각 서비스마다 분리해서 처리하느냐가 큰 차이
사이드카가 많아져서 생기는 중복 오버헤드가 많을까, 비대해진 하나의 객체가
오버헤드가 많을까
내부에 직접 통신하면서 트래픽을 제어할 수 있는 것은 장점
api gateway의 상위호환이 되려고 한다

istio
- 트래픽 모니터링 가능
- 트래픽을 제어할 수 있다
- 각 서비스마다 분리되어 있어서 단일 고장점이 아니다.
- retry 및 timeout 동작

nginx(api gateway)
- 단일 객체
- 트래픽 제어

#### nginx canary
```
metadata:
  annotations:
    nginx.ingress.kubernetes.io/canary: "true"
    nginx.ingress.kubernetes.io/canary-weight: "20"
```

#### kubernetes supports cluster
- < 5000 nodes
- < 150000 pods
- < 300000 containers
- < 100 pods per node

#### kubernetes access remote cluster
`scp <user>@<ip>:/home/vagrant/.kube/config ~/.kube/config`

#### kubernetes dns
kube-dns
coredns 1.12 버전부터 사용, 호환성을 위해 라벨링은 kube-dns로 되있다

`myapplication.namespace.svc.cluster.local` 형식으로 되있다
- https://jonnung.dev/kubernetes/2020/05/11/kubernetes-dns-about-coredns/

## Test
#### test
- how to test account system?
    - check send complete
    - check response code
- stress test per process
    - `while true; do curl http://localhost; done`
    - hpa
        - when do switching, connection is waiting?
    - how to destroy one pod
    - recovery time in replicaset
- image to rollup, rollback
- ci/cd

Spinnaker - build tool
Envoy - proxy, c/b, network tool

- [x] image size is matter for performance? ✅ 2026-03-18
	- matter for build time

1. build image
    - `docker build shdkej/imagename:tag .`
    - `docker login`
    - `docker push shdkej/imagename:tag`
2. deployment, service
    - `kubectl apply -f file.yml`
3. test
    - `kubectl run -it curl --image=radial/busyboxplus:curl `
    - `curl http://deploy-name:port`
4. port forward
    - `kubectl port-forward svc/svc-name 8080:8080`
5. client run
6. check some signal
7. report how many success is

case 1. normal string output check - 100000 user
    - for 10000 -> 24s
    - for 100000 -> 1m30s
    - goroutine 100000
        - server can't accept
case 2. stream output check


파드하나에 접속량을 몰아서 뻣는 경우 테스트
노드 하나에 몰아서 테스트
전체에 영향가게 테스트
api서버가 어떻게 부하를 받는지 확인


## Plugin
#### helm k3s Kubernetes cluster unreachable error
set `export KUBECONFIG=/etc/rancher/k3s/k3s.yaml`
https://github.com/rancher/k3s/issues/1126

#### eks vs ec2 autoscale and setting kubernetes vs kubernetes hpa

#### container serverless
- knative, lstio, open-faas

#### k3s
- token `/var/lib/rancher/k3s/server/node-token`
- join
    - `curl -sfL http://get.k3s.io | K3S_URL=https://192.168.0.50:6443 \ K3S_TOKEN=join_token_we_copied_earlier sh -`
- connect remotly
    - `scp root@ip:/etc/rancher/k3s/k3s.yaml ~/.kube/config`
    - replace 127.0.0.1 -> remote ip

#### k3s monitoring
- `kubectl apply -k github.com/premist/k3s-kube-prometheus/setup`
- `kubectl apply -k github.com/premist/k3s-kube-prometheus`

#### k3s helm
! Kubernetes cluster unreachable
- `export KUBECONFIG=/etc/rancher/k3s/k3s.yaml`
- or `kubectl config view --raw >~/.kube/config`

#### k3s connect remotely to the cluster
```
mkdir ~/.kube
scp <user@ip>:/etc/rancher/k3s/k3s.yaml ~/.kube/config
sed -i '' 's/127\.0\.0\.1/192\.168\.0\.22/g' ~/.kube/config
```

#### helm
chart.yml
value.yml
templates/
charts/

install `helm install <name> <chart>`
상태 보기 `helm status <name>`
업그레이드 `helm upgrade -f <value.yml> <name> <folder>`
지우기 `helm del <name>`

#### helm install from local
`helm install <name> <directory> --values <values.yaml>`
or just setting key
`helm install <name> <directory> --set <key=value,key2=value2>`

#### turn on and access to grafana in kubernetes nodes
- build kubernetes setup -- vagrant
- access nginx from just node
    - `kubectl create deployment --image nginx my-nginx`
    - `kubectl expose deployment my-nginx --port=80 --type=LoadBalancer`
- access from master node
- deploy grafana
- add kubernetes monitoring script

#### kubernetes load balancer
metallb

#### kubernetes network service test
istio
consul
load balancer

#### kubernetes tool
chaos-mesh
spinnaker
knative

#### deploy
deploy spinnaker

kubernetes는 github에서 돌아가야 한다. 근데 로컬에서도 똑같이 할 수 있어야 한다
github action에 종속되지 않고 CI를 하려면 스크립트를 호출하는 방식으로 해야하나
github action server와 비슷한 서버를 만들어서 에러 시 리다이렉트 해야하나
jenkins는 자체 서버를 돌리니까 이를 이용해야 하나

#### 인프라 관련 툴과 서비스 관련 툴을 분리하면 좋을 것 같다
- 모니터링, 로깅,
- 보안, 리버스 프록시
- 실제 로직 구동 앱
- 미들웨어(카프카)

#### 쿠버네티스 네임스페이스를 어떻게 분리할까
지금 istio, argocd, monitoring으로 나눠져있는데
그러면 monitoring에서 다른 네임스페이스를 참조할 수 있나?

production 과 development로 나누면 똑같은 파일로 두번 apply하면 되나?

#### kubernetes local image 사용하기
- `image` 밑에 `imagePullPolicy`를 `Never`로 설정한다
- minikube 사용 시 `eval $(minikube -p minikube docker-env)` 입력
- docker image를 새로 빌드해야한다.

#### RBAC
role-based access control
matching user - role

- ServiceAccount
- Role
- RoleBinding
- ClusterRole
- ClusterRoleBinding

Role과 ClusterRole의 차이
- Role은 네임스페이스 하나에만 할당되고 ClusterRole은 여러개가 되며, 허용범위가
  넓다.
- Cluster라 함은 Master와 Node의 범위다.

service account 생성
```
kind: ServiceAccount
metadata:
  name: developer1
  namespace: team1
```

허용할 api와 리소스, 명령어를 지정해준다
```
kind: Role
metadata:
  ...
rules:
- apiGroups: ['', 'apps']
  resources: ['pods', 'deployment']
  verbs: ['get', 'list']
```

롤 바인딩 파일에서 서비스 어카운트와 롤을 매칭해준다
```
kind: RoleBinding
metadata:
  ...
subjects:
- kind: ServiceAccount
  name: developer1
  apiGroup: ""
roleRef:
  kind: Role
  name: role-dev
  apiGroup: rbac.authorization.k8s.io
```

#### argocd
```
# kubernetes에 argocd 올리기
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl patch svc argocd-server -n argocd -p '{"spec": {"type": "LoadBalancer"}}'
## port 확인하거나 port-forward 해서 접속 가능


# 로그인이나 클라이언트 명령 처리 시 클라이언트 툴 설치
VERSION=$(curl --silent "https://api.github.com/repos/argoproj/argo-cd/releases/latest" | grep '"tag_name"' | sed -E 's/.*"([^"]+)".*/\1/')
curl -sSL -o /usr/local/bin/argocd https://github.com/argoproj/argo-cd/releases/download/$VERSION/argocd-linux-amd64
chmod +x /usr/local/bin/argocd

# 로그인 후 비밀번호 변경 (기본값은 파드 이름)
export ARGOCD_PASSWORD=`kubectl get pods -n argocd -l app.kubernetes.io/name=argocd-server -o name | cut -d'/' -f 2`
argocd login <ARGOCD_SERVER>
argocd account update-password
```
```
echo "test1"
echo "test2"
echo "test3"
```

argocd 에서 helm 이용하기 `argocd app set <name> --values <value.yml>`

#### kubernetes monitoring
https://gruuuuu.github.io/cloud/monitoring-02/#
1. cluster role
2. configmap
3. prometheus deployment
4. node exporter daemonset & service
5. prometheus service

configmap... 필요한건가

#### istio
하나의 팟 관리를 위해 각 팟마다 관리용 팟을 생성하는 사이드카 패턴을 이용해서 각 서비스를 관리
관리용 팟이 들어오고 나가는 네트워크를 모두 처리함으로써 로깅, 모니터링,
디스커버리 모두 가능해진다
- 리소스 사용이 2배가 되겠네?
    - 경량 프록시라서 리소스가 2배는 아니다
- envoy를 이용해 프록시를 한다
- 파일럿을 통해 디스커버리, 로드밸런싱
- 시타델을 이용해 인증서, 키 관리

서비스 메시가 있으면 서비스는 통신에 신경 쓸 필요가 없나?
- 통신은 메시지로 하고, 서비스 통신의 프록시를 해준다

istio 자체의 gateway를 이용해 라우팅 할 수 있다

#### istio 설치
```
curl -L https://istio.io/downloadIstio | sh -
cd istio-1.9.0
export PATH=$PWD/bin:$PATH
istioctl install --set profile=demo -y
```

side inject enable
```
kubectl label namespace default istio-injection=enabled
kubectl label namespace istio-system istio-injection=enabled
```
apply bookinfo
apply bookinfo-gateway
apply grafana, prometheus

```
export INGRESS_HOST=$(minikube ip)
export INGRESS_PORT=$(kubectl get svc istio-ingressgateway -n istio-system \
                    -o jsonpath='{.spec.ports[?(@.name=="http2")].nodePort}')
export GATEWAY_URL=$INGRESS_HOST:$INGRESS_PORT
```

- bookinfo 가 과부하를 일으킨다

#### istio routing /, /tag, /tag/:tag 값 적용시키기
- httpbin 이라는 서비스로 istio가 예제를 제공해주고 있다.
- 이걸로 테스트하니까 match로 지정해주지 않아도 하위 url도 다 전달해준다.
- 여기에 ingress를 달아주니까 주소기반으로 라우팅도 된다.
    - 같은 호스트로 인그레스를 달아주니까 두 서비스를 섞어서 라우팅해준다
- ingress에서 path를 /header로 지정해주면 /header로 찾아간다
    - 주소를 /v2로 해놓았을 때 v2라는 주소가 없으면 루트로 찾아가나?
        - /, /aaa가 설정되있으면 /ccc를 넣어도 / 가 있어서 /로 인식한다
    - whoami 서비스는 이상한 주소로 넣어도 다 받아주고, httpbin은 url
      못찾는다는 에러를 준다.
    - ingress에서 지정해주는 주소가 루트로 인식하는 줄 알았는데, 그게 아니라
      매칭을 해주는거였다.
        - traefik에서는 원하는 주소를 넣을 수 있어서 헷갈렸던 것 같다.
- ingress에서 여러 주소를 한 서비스에 넣으려면 콤마(,)로 구분하면 된다

#### knative istio
- before use knative, install istio first.

#### spinnaker
spinnaker 설치를 halyard를 통해서 해야 한다
```
mkdir -p ~/.hal/kube
cp ~/.kube/config ~/.hal/kube/config
chmod 755 ~/.hal/kube/config

docker run -p 8084:8084 -p 9000:9000 \
    --name halyard --rm \
    -v ~/.hal:/home/spinnaker/.hal \
    -it \
    us-docker.pkg.dev/spinnaker-community/docker/halyard:stable

docker exec -it halyard bash

### initial in container
$ source <(hal --print-bash-completion)
$ hal config provider kubernetes enable
$ hal config provider kubernetes account add <my-account> \
    --context $(kubectl config current-context)
$ hal config features edit --artifacts true
$ hal config deploy edit --type distributed --acount-name <my-account>
```

set persistent store
- we will use minio, why?
install minio
```
helm install minio -n spinnaker \
    --set accessKey=<access_key> \
    --set secretKey=<secret_key> \
    stable/minio
```

spinnaker deploy
```
$ hal deploy apply
! failed check for namespace/spinnaker is null
> kubectl get pod >> error >> no search file or directory '/home/sh/.minikube/'
>> cp -r ~/.minikube ~/.hal/

### open access ip
kubectl edit svc spin-deck -n spinnaker
# edit ClusterIP to NodePort,
# add nodePort: 30900

kubectl edit svc spin-gate -n spinnaker
# edit ClusterIP to NodePort,
# add nodePort: 30808

$ hal config security ui edit \
    --override-base-url "http://<HOST_IP>:30900"
$ hal config security api edit \
    --override-base-url "http://<HOST_IP>:30808"
$ hal deploy apply
```

connect to '<HOST_IP>:30900' in browser

#### kubernetes를 쓰면서 쉽게 실수하는 10가지
1. 리소스 설정 (cpu, memory)
2. 헬스 체크(liveness, readiness)의 차이에 따른 사용
3. 모든 서비스에 로드밸런서 달아버리는 것
4. 쿠버네티스가 모르는 자동확장(?)
5. 권한 관리 부재
6. Anti Affinity 설정(pod가 node에 분산해서 실행하지 않으므로 명시적 설정 필요)
7. PodDisruptionBudget 설정(pod 최소필요량(minAvailable))
8. 클러스터 공유(네임스페이스는 환경 분리가 안되므로 차라리 클러스터를 나눠라)
9. `externalTrafficPolicy: Cluster` 설정은 네트워크 지연을 일으킬 수 있다
10. 클러스터를 애완동물처럼 다루기 + 마스터에 너무 큰 부하주는 것
11. +1. latest tag 사용하는 것
- https://coffeewhale.com/kubernetes/mistake/2020/11/29/mistake-10/

#### kubernetes in VCNC
상용 kubernetes를 위한 추가 도구

ingress - ingress controller
- nginx vs aws nlb
- Class ELB는 동시에 많은 연결을 처리하려면 웜업이 필요하다
- nlb는 gRPC를 지원하지 않는다.
- 트래픽 흐름: NLB - NodePort - NGINX ingress controller - service
    - 외부 로드밸런서를 추가하는 것이 클러스터 오토스케일러를 추가하는 것처럼
      불가피한 것일까

AWS IAM을 사용하기 위해 kube2iam 사용 (19년 03월) -> EKS에서는 지원될 듯

로그
- fluentd를 daemonset으로 노드마다 실행해서 cloudwatch로 전송
- https://github.com/fluent/fluentd-kubernetes-daemonset

모니터링

https://engineering.vcnc.co.kr/2019/03/kubernetes-on-aws/

#### eks 참고사항
쿠버네티스 버전 업 시 전체 노드 새로 올린다?

EKS의 파드들이 IAM을 인증받는 방법은?
- kube2iam

EKS에서는 워커 노드 당 Pod 개수 제한이 있다 - flannel을 쓰면 해결되지만 기본은
제약이 있다.

ECS, fargate, lambda 차이는?
- Fargate: 서버리스 컨테이너

AZ, multi region도 지원해주나?

네트워크 구조
- Region - VPC(논리적) - subnet - AZ - route table - Security groups -
- vpc, subnet, route table 각각 cidr을 설정 가능하다?

nginx-ingress deprecate 됐고, ingress-nginx를 쓰게 된다.

eks에서도 kubernetes metrics-server를 통해서 오토스케일링 조절하나?
- cluster autoscaler라는게 있다

부하 테스트
`ab -c 200 -n 200 -t 30 http://$(kubectl get ingress/backend-ingress -o jsonpath='{.status.loadBalancer.ingress[*].hostname}')/contents/aws`

- provider "kubernetes"는 뭐지
	- kubernetes manifest 를 terraform 으로 관리 할 수 있음

#### 배포 후 롤백 테스트
지금 서버에 버전 두 개 만들어서 올리고 배포 후, 테스트하고 롤백하는 것 10초 컷
gif로 만들어보기

```
docker build -t <image:tag> .
docker push <image:tag>
kubectl set image deployment/<name> <name>=<image:tag> --record
kubectl rollout history deployment/<name>
```

띄워져 있어야하는 팟 개수 / 현재 개수 확인 바로 할 수 있는 방법은?
- `kubectl get deploy -A`

카오스 툴 띄워서 회복 잘 하는지 테스트
- 동작안함..ㅠㅠ

#### helm을 안쓰고 kubernetes로 가변적인 배포를 쉽게 할 수 없을까
helm에 install --values도 values 파일을 작성해야하는데, 이러면 그냥 kubernetes
snippet으로 만들어도 큰 차이는 없을 것 같다...
괜히 helm을 안깔아도 될 것 같은데

gist에 파일을 올려놓고, 설정파일에 이름을 넣어서 이름 확인해서 어떤 gist를
가져올지만 정해서 불러와서 실행시키면 되겠다.
gitkube라는 서비스도 있다. kubernetes 안에다가 리소스를 만들어놓고 감시하는
컨셉이다

이제 세부적인 설정이 필요해지면 어떻게 수정하지

#### 클러스터 네임스페이스 컨텍스트
- 컨텍스트 안에 클러스터, 사용자, 네임스페이스가 있음
- $KUBECONFIG 에 새로 생성한 config 파일을 넣으면 --kubeconfig config-demo 명령어를 안쳐줘도 됨

```bash
source <(kubectl completion zsh)  # 현재 셸에 zsh의 자동 완성 설정
echo '[[ $commands[kubectl] ]] && source <(kubectl completion zsh)' >> ~/.zshrc # 자동 완성을 zsh 셸에 영구적으로 추가한다.
```

##### 새로운 유저로 get pod 하기
- 인증서 등록
- config-demo 만들기
- role 만들기
- roleBinding 만들기
- CSR 만들기
- 인증서 approve 하기
- auth can-i 실행해서 확인

##### 인증서 재설정 필요
minikube 재시작 후 서버 포트 변경됨
- minikube context에서
- `openssl genrsa -out developer.key 2048`
- `openssl req -new -key developer.key -out developer.csr -subj "/CN=developer"`
- `k apply CSR.yaml`
- `k certificate approve developer`
- `k auth can-i list pods --as developer`

-----------------------------------------------------------------------

## Kubernetes External Library Installation
#### 설치
- `curl -s https://packages.cloude.google.com/apt/doc/apt-key.gpg | apt-key add -`
- `/etc/apt/sources.list.d/kubernetes.list` 파일에
  - `deb https://apt.kubernetes.io/ kubernetes-xenial main` 입력
- `apt-get update && apt-get install -y apt-transport-https curl`
- `apt-get install kubelet kubeadm kubectl`
- `sudo swapoff -a`
- `sed -i '9s/^/Environment="KUBELET_EXTRA_ARGS=--fail-swap-on=false"\n/' /etc/systemd/system/kubelet.service.d/10-kubeadm.conf`
- `sudo sed -i '/ swap / s/^\(.*\)$/#\1/g' /etc/fstab`

초기화
- `kubeadm init --pod-network-cidr=10.244.0.0/16 --ignore-preflight-errors Swap`

네트워크 설치
- flannel
  - `kubectl apply -f https://github.com/coreos/flannel/raw/master/Documentation/kube-flannel.yml`
- calico
  - `kubectl apply -f https://docs.projectcalico.org/v3.10/manifests/calico.yaml`
- weave
  - `kubectl apply -f "[https://cloud.weave.works/k8s/net?k8s-version=$(kubectl version | base64 | tr -d '\n')](https://cloud.weave.works/k8s/net?k8s-version=$(kubectl version | base64 | tr -d '\n'))"`

flannel 설치 시 coredns 안붙음.
calico로 설치
https://docs.projectcalico.org/v3.10/getting-started/kubernetes/

Slave node 접속
- `kubeadm join 192.168.0.3:6443 --token 8nt7ze.bm7pa8pi3t1jgr70\ --discovery-token-ca-cert-hash  sha256:4337d62bce67b7ebf55466da74dfa8deb7cda3632ce5054bcc24b1fe3fcf2bff`

token 생성 및 확인
- `kubeadm token create`
- `openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | openssl dgst -sha256 -hex | sed 's/^.* //'`

Node 제거
- `kubectl delete node <node-name>`

Master reset
- `kubeadm reset`

scale 늘리기
- `kubectl scale deploy <deploy_name> --replicas=10`

#### helm
kubernetes package manager

`curl https://raw.githubusercontent.com/kubernetes/helm/master/scripts/get | cat > /tmp/helm_script.sh \ && chmod 755 /tmp/helm_script.sh && /tmp/helm_script.sh --version v2.8.2 helm init --upgrade`
출처: <https://sktelecom-oslab.github.io/Virtualization-Software-Lab/Helm/>

- `kubectl create serviceaccount --namespace kube-system tiller`
- `kubectl create clusterrolebinding tiller-cluster-rule --clusterrole=cluster-admin --serviceaccount=kube-system:tiller`
- `helm init --service-account tiller --upgrade`
- `helm update repo`
- `helm install stable/redis --version 3.3.5`

repo 추가
- `helm repo add stable https://kubernetes-charts.storage.googleapis.com/`
출처: <https://stackoverflow.com/questions/43499971/helm-error-no-available-release-name-found>

helm init
- search
- install
- repo update
- list
- delete

#### Kompose
docker-compose to kubernetes yaml
출처: https://kubernetes.io/docs/tasks/configure-pod-container/translate-compose-kubernetes/#build-and-push-docker-images

```
curl -L https://github.com/kubernetes/kompose/releases/download/v1.21.0/kompose-linux-amd64 -o kompose
chmod +x kompose
sudo mv ./kompose /usr/local/bin/kompose
kompose up
kompose convert
kubectl apply -f <file>
kompose down
```

#### Statefulset PV SC
Statefulset을 사용하기 위해 pv를 만들어야 하고
pv를 만들기 위해서 storageclass가 필요

storageOS 설치
출처: <https://docs.storageos.com/docs/platforms/kubernetes/install/1.10>

SC default 설정
- `kubectl patch storageclass fast -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'`
출처: <https://proinlab.com/archives/2308>

SC default 해제
- `kubectl patch storageclass <your-class-name> -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'`

glusterfs pv pvc 예제
- https://teamsmiley.github.io/2019/06/29/kubernetes-glusterfs/
- https://docs.okd.io/latest/install_config/storage_examples/gluster_example.html


#### glusterfs 설치
gfs1, gfs2 라는 서버가 있다고 하자.
- 양쪽 서버에서 /etc/hosts에 host 이름 둘 다 적어준다
```
sudo apt-get install software-properties-common
sudo add-apt-repository ppa:gluster/glusterfs-5
sudo apt-get update
sudo apt install glusterfs-server
sudo ufw allow proto any from <상대아이피> to <자신아이피>
sudo service glusterd start

sudo gluster peer probe gfs2 # gfs1에서는 gfs2를, gfs2에서는 gfs1을 둘 다 입력
sudo mkdir -p /gluster/fs
sudo gluster volume create vol replica 2 transport tcp gfs1:/gluster/fs gfs2:/gluster/fs force
# (루트 파티션에는 볼륨 설정 안하기를 권하고 있으나 강제로 가능)

sudo gluster volume start vol
sudo mkdir -p /mnt/gluster
sudo mount -t glusterfs <자신아이피>:/vol <마운트할 폴더> # (양쪽 서버에서 실행)
```
- /gluster/fs/ 는 파일 저장되는 공간
- /mnt/gluster 는 마운트 시켜서 사용하는 공간

/etc/fstab에 추가
- `gfs1:/vol /mnt/gluster glusterfs defaults,_netdev 0 0`

peer 추가 시
- `gluster volume add-brick glus_vol gluster5:/data1/gluster gluster6:/data1/gluster`
출처: <http://junhyung2.blogspot.com/2014/12/7-glusterfs.html>

volume 삭제
- `gluster volume remove-brick vol_dist vmlnx005:/data`
출처: <http://blog.syszone.co.kr/3038>

Glusterfs 로 data volume 구성.
볼륨형태
- Replication : 완전 복제
- Distributed : 분산 저장, 파일별로 분산
- Striped     : 완전 분산 저장, 하나의 파일도 분산, I/O 성능 향상, 하나의 서버가 죽으면 파일 유실

Volume2가 꺼졌다가 켜지면 동기화가 어떻게 되는지?

목표
- 스웜으로 두개를 킨 후 하나의 서버를 종료 시켜도 접속 가능하게
- DB 컨테이너 생성 시 볼륨을 시킨다

[[Troubleshooting#kubernetes]]

#### EKS 를 쓰면 겪게 되는 현업 문제
- 네트워크 복잡성


#### 쿠버네티스에서 네임스페이스에 메모리시피유 리퀘스트 리밋을 설정할 수 있다?
그럼 다른건 어떤걸 할 수 있지?
- 접근 제어
- 리소스 할당

#### kubernetes에서 같은 네임스페이스에서 연결하는 방법은?
서비스로 클러스터 ip는 오픈
서비스 이름으로 인식은 한다.
그러면 서버에서 호스트 명을 서비스명과 맞춰줘야 한다.



#### CKA 공부하면서
- taint는 방어의 개념. toleration과 매칭되어야 열리는데 toleration을 설정한다고 꼭 거기로 가는 건 아니다. 방어의 개념이고 거기로 붙이는게 하는건 또 다른 게 있음
	- tolerationSeconds를 지정하면 toleration이 매칭되면 계속 열리는게 아니라 시간을 같이 설정하게 되서 그 시간동안 열림. taint가 지워지면 그냥 거기 있고 taint가 남아 있으면 팅김
	- not-ready 같은걸 기본적으로 세팅하는데 이건 seconds도 같이 있어서 고장난 서버에 오래 있지 말라고 kubernetes에서 기본 설정하는것이 있음
- 이걸로 기존에 있는 pod 쫓아내는 역할도 함 NoExecute를 쓰면. 스케줄링으로 이런걸 걸어서 쫓아보내게 할 수도 있음
- 다른걸로는 NodeSelector(기본), NodeAffinity(확장), PodAffinity, PodAntiAffinity 가 있음
- drain과 cordon도 헷갈리는 개념
- readness, liveness 를 하이브리스 서버 정상 신호와 연결할 수 있을까
- 쿠버네티스 외우면 좋을 것
	- namespace 단위
	- cluster 단위
- kubernetes는 설정파일을 설정용과 접속용 따로 분리해놨다
- kubelet은 /etc/kubernetes/kubelet.conf 에 전역 접속관리 설정파일이 있고
- /var/lib/kubelet/config 에 설정관리 파일이 있다. 이게 configmap에 들어감. 근데 이게 끝이 아니라
- /lib/systemd/system/kubelet.service 에 서비스 관련 설정파일이 또 있다 (그 밑에 확장 설정 파일 또 있음) 이건 service 자체를 띄우기 위한 설정이라 kubelet 자체가 안뜨면 여기서 본다
- kubernetes와 접속이 안되면 /etc, 안에서 뭔가 에러가 나면 /var/lib/kubelet


```bash

containers: 
- name: node-app 
  image: your-pm2-image:latest 
  lifecycle: 
    preStop: 
      exec: # 중요: 네트워크 전파를 위해 10초 대기 
        command: ["sh", "-c", "sleep 10"]


while true; do curl -s -o /dev/null -w "%{http_code}\n" http://<SERVICE_IP> sleep 0.1 done


kubectl delete pod -l app=pm2-app
또는
kubectl rollout restart deployment pm2-app


1. while 스크립트를 돌리고 pod을 종료시켜본다. 에러가 뜨는걸 확인한다
2. preStop을 달고 while 스크립트를 돌리고 pod을 종료시켜본다. 에러가 안나는걸 확인한다
3. 에러가 난다면 추가작업 필요. 혹은 pm2 kill_timeout을 늘려줘야 할 수도
```



CPU 사용량 많은 노드 혹은 파드를 찾기
```
k top node --sort-by=cpu
```

Taint가 없는 Node의 개수를 파일로 저장  
```
k get node -o custom-columns=NAME:.metadata.name,TAINTS:.spec.taints --no-header | grep -w "none" | wc -l > file.txt
```

서비스 실행 후 켜는 명령어
```
systemctl status kubelet
systemctl start kubelet
systemctl enable kubelet
journalctl -u kubelet -f
```


# My Space


## 확장 가능하고 변경이 쉬운 환경 구축하기.

- 내가 만든 서비스들을 쉽게 띄울 수 있는 나만의 환경 구축
- Kubernetes는 확장 가능하고 변경이 쉬운 최적의 환경이고 직접 사용해보면서 깊게 파고들고 이해한다.

## 요구사항
#### 개인 서버 구축
- IaC로 되어야 한다
- 원할 때 접속, 배포가 쉽게 되어야 한다
- 재구축이 바로 되어야 한다
- 서버를 돌리고 있는데 서버가 지저분해져서 다시 쌓아올리고 싶을 때 원하는 상태로 바로 만들 수 있어야 한다 - vagrant kubernetes setting need too many time
- 쿠버네티스 안에서 돌리고 에러 한눈에 확인 필요
- 카오스 몽키가 로그 서버도 멈추게 할 수 있나? -> yes
- 앱은 이미지만 만들고 배포는 인프라에서 처리한다

## 환경 세팅

#### 진행 이력
1. Kubernetes를 Cloud에서 호스팅한다
	- 비용이 월 10만원 이상 들게 된다
	- 무산
2. Digital Ocean의 관리형 Kubernetes를 쓴다
	- 사양이 낮으면 서비스가 제대로 돌지 않는다
	- 무산
3. Oracle Cloud에 무료 ARM 고사양 서버가 제공된다
	- 거기에 K3S로 IaC를 구성해서 돌린다
	- 진행중

#### 필요한 리소스
클라우드 페이팔 연동해서 n26 매달 빠져나가게 설정
한달 5유로 정도면 100개월 사용 가능

- price of 3 nodes
	- aws(RAM 1G): 0.72
	- gcp(f1-micro RAM 0.6): 1 free, 2 0.36
	- gcp(e2-micro RAM 1G): 0.60
- network more. disk 1G free
- How many pod can run in 1 cpu 512 ram
- kubernetes use 1GB ram
- Build Kubernetes server hybrid
- Check cloud fee
- Run Logging monitoring app
- kubernetes test
- 롤링 업데이트 롤백 테스트
- 카나리 배포 테스트
- 기본 디플로이먼트 실행 후 스트레스 테스트 - cpu 500m, ram 500m 설정 시 nginx 성능 테스트
- auto scaling 배포 후 스트레스 테스트 - 위의 디플로이먼트를 auto scaling 할 시 중단이 없는지 테스트
- 쿠버네티스 성능 테스트
  - 블로그 포스트 작성
- 페일오버, 이중화 확인
- Mlops 서버에 배포
  - 모델 바꾸고 푸시하면 바로 업데이트 되도록
- 고 gRPC 서버 배포
  - 푸시하면 배포

#### 확장 가능한 최소한의 인프라

- 3노드 쿠버네티스
- 로드밸런서
- 로그 수집
- 모니터링
- API 서버
- feedback
- ci/cd tool

- 리소스 최적화 버전 kubernetes 관리
	- 노드 3대
	- 근데 리소스가 적어도 돌아가야 한다
	- opentelemetry 좀 설정하려니까 리소스 부족해서 뜨지도 않았다
	- 인스턴스 용량 및 대수 관리를 해야한다

#### 사용하는 서비스
- kafka, redis, mongodb, hadoop, rdbms
- 기본 앱
	- cert-manager
	- ingress-nginx

#### 메시징 시스템

텔레그램 봇이 SNS로 입력받은 메시지를 발송하도록 되어 있다
- MyQueue
- SNS -> SQS(MyQueue) -> Lambda -> 텔레그램 API

note-reminder가 이 SNS로 메시지 보내서 노트 리마인더를 보내고 있다
- Lambda -> SNS -> SQS(MyQueue)


#### 버전 확인해서 업데이트 필요
- eks
- nginx
- autoscaler
- terraform
- lb controller

---

## 2026 세팅 다시하기
Oracle이 ARM 인스턴스도 꽤나 크게 지원해줘서 이걸로 다시 시도

- oracle cloud 적극 활용
	- arm 1 (1 cpu, 6 ram) : 146.56.164.125 - worker
	- arm 2 (2 cpu, 12 ram) : 193.122.121.37 - system
	- amd 1 (1 cpu, 1 ram): 152.70.93.64 - worker
	- amd 2 (1 cpu, 1 ram) : 64.110.75.53 - 실험용

- CI/CD 세팅
	- space에 argocd를 app을 띄우도록 되어있고
	- argocd는 auto sync로 설정되어 있고
	- argocd/apps 안의 내용이 바뀌면 업데이트 된다
	- argocd/apps 에는 argocd application 설정파일이 있다. 즉 앱은 자동생성
	- 프로젝트레포에 ci_template을 가져가서 ci 돌리면
	- space로 argocd 폴더의 태그를 수정하는 커밋을 날리고 싱크된다

## 2025 세팅 다시하기

디지털오션에 세팅하려다가 비용문제로 멘붕 중단

#### 07-24

- 모니터링 서버 띄우기까지만 일단 해보기
- 내일은 ssl 설정 해봐야겠다. cert-manager를 설정해야함. 일단 주석처리.
- ingress controller 부터 안뜨는데
	- rbac에서 pods 리소스 get 권한이 없었다고 함.
	- 근데 terraform으로 업데이트 안되서 kubectl patch로 수정됨
	- 아하. 노드가 부족하니까 거기서 계속 왔다갔다하면서 시간도 오래 걸리고 동작도 막힘
- 리소스가 적으니까 되게 다 막히고 잘 안된다
- 그냥 k3s 를 띄워서 하는게 나을수도


#### 07-23

- kube config 추가하기
	- `export KUBECONFIG=~/.kube/config:~/.kube/my-k8s-kubeconfig.yaml`
	- `kubectl config get-contexts`
	- `kubectx` 로 추가된거 선택
	- `k get node` 로 확인
- 앱을 띄우는걸 argocd로 할까 아니면 terraform으로 그냥 할까
	- n8n 같이 내가 소스 관리 안하는건 그냥 terraform으로 해도 될 듯
- https://github.com/digitalocean/container-blueprints/tree/main/DOKS-CI-CD
	- 이거도 해볼만 할듯 tekton을 CI로, argocd를 CD로, knative로 serverless
- 로드밸런서 추가
- 모니터링 telemetry 추가
- ha 추가할 때 비용 드나?
	- controlplane ha 는 $40 든다
- autoscale은 지원해주는데 안쓰려다가 일단 쓰고 모니터링 해본다
	- 이거 autoscale 옵션은 어딧지?
	- 이것도 terraform으로 설정하면 됐음
- nginx ingress controller는 따로 marketplace에서 깔아줘야한다
- signoz 설치
	- clickhouse도 설치해야하고 좀 리소스를 많이 먹는 듯 싶다
- nginx ingress controller로 설정하고 쓰는게 loadbalancer 1개로 쓸 수 있고 설정도 용이해서 좋음
	- ingress controller도 리소스를 쓰는거다
- dns 설정은 수동으로 해줘야겠지? -> 테라폼으로 확인
- ingress 경로 맞춰주기
- 내일은 노드들이랑 파드들 한눈에 모니터링 할 수 있게 해보고 싶다

#### 09-10
- kubernetes 환경을 적당하게 돌리려면 인프라 유지비용이 월 5만원 이상 든다. 이건 좀 과한 듯. minikube로 연습을 하되 서버리스로 잘 관리하는 걸 연마해야겠다. kubernetes의 운영적 문제를 따로 잘 확인해봐야겠다.

## 2025 이전
#### kubernetes cloud host

- 월 5천원 정도만 쓰는 인스턴스 하나 구해서 페이팔 연동, 피씨에서 접속
- 어떤 호스트, 어떤 인스턴스를 쓸지
- 네트워크, 디스크 가격은 어떻게 되는지 확인.
- 쿠버네티스 돌려서 테스트 하는 것까지 블로그 글 작성

1. aws, gcp
2. cpu, ram
3. 네트워크 설정
4. 쿠버네티스 구동(단독형으로 쓸까...)

#### digital ocean 으로 쿠버네티스 구축

- 필요한 정보
	- do api token
	- 스페이스를 만들어야 한다
	- s3 endpoint, region
- compute instance가 droplet 이라는 명칭으로 되어있다. aws에서 ec2 인것처럼
- block storage는 뭐지
- TLqkf space access key가 안맞다고 계속 에러난다
	- Tlqfk .terraform 에 데이터가 저장되어있어서 그랬다. 삭제 후 진행하니 된다
- 테라폼 13 버전 위부터 provider 에서 required_provider로 바꿔야하고,
	- 14버전에서는 source="digitalocean/digitalocean" 으로 설정해줘야 한다
- kubernetes를 DIY로 하는 것은 3노드를 사용하면 15$/month
	- kubernetes 서비스를 제공하는 것을 사용하면 10$/month
	- 자체 쿠버네티스 서비스를 사용할 때 추가요금 내는게 없는지 확인해봐야겠다
		- 한 노드당 10$였다.. ㅋㅋ
- provision file 에서 ssh key 퍼미션 400으로 바꿔줘야 한다
- ansible에서 로컬 네트워크로 전달이 안된다
- python interpreter 설정 해줘야 한다
- [x] argocd 깔고,
- [x] 모니터링 깔고,
- [x] 로드밸런서 깔고,
1. 모니터링으로 상태 확인 해야한다.
2. 모니터링 서버는 로드밸런서로 접속 잘되게 설정한다
3. argocd로 배포할 때 상태를 본다.
- 마스터 서버를 hosts에 등록해놔야겠다
- 로드밸런서를 cloud에서 생성 안해도 로드밸런서가 켜질까?
- grafana를 구동하는데 리소스가 많이 든다
- grafana가 문제가 아니라 k3s를 돌리는 것만으로도 0.9G 메모리를 먹었다.
- traefik이 디폴트로 깔려있다.
- dashboard를 쓰도록 configmap을 설정한다
- scale을 0으로 했다가 1로 해서 리스타트한다.
- port forwarding을 해주니까 로컬에서 localhost로 접속이 된다??
  - kubectl port forwarding 은 입력하는 호스트를 인식해서 실행되나보다
- grafana 올린거에 service를 찾아서 ingress 붙여주니까 잘 된다
- traefik으로 name based routing을 하니까 접속은 되는데 사진은 못받아왔다
	- grafana도 잘되는 걸로 봐서는 ingress가 단일 주소만 받아오는건 아닌듯
- [x] digital ocean dns 세팅해서 휴대폰으로 접속 확인
  - cloudflare 를 terraform으로 올려서 dns를 쓰도록 해야겠다
- [x] 상태 모니터링 알림 추가 ✅ 2026-05-24
- 배포 시 상태 추적해서 오버로드 발생하면 바로 알림 오는지 확인
- 알림 받으면 바로 롤백하는 것도 해본다
- 내부 시스템은 내부적으로만 traefik으로 설정해놓으면 되겠다
- grafana.system 정도로 /etc/hosts만 다 설정해주면 로컬용으로 쓸 수 있겠다
- [x] golang으로 api 서버 만들어서 telegram 보내는 것도 등록 ✅ 2026-05-22
  - 추상화 잘 해서 telegram을 바로 slack으로 대체 할 수 있도록

#### 나의 Kubernetes 시스템 운영

- mcp 돌리고
- langconnect 라는거 돌려볼까
- n8n 돌리고
- 버전 관리 계속 체크하게 해보고
- keda
- karpenter
- grafana loki prometheus
- 키값 vault로 관리
- argocd 또는 spinaker 테스트 환경

EKS는 클러스터 운영비만 최소 월 $72 라서 무리가 있다
여기에 ALB도 달면 월 20달러가 더 나온다
eksctl을 쓰면 간단한 yaml로 eks를 띄울 수 있다

```yaml
# cluster.yaml
apiVersion: eksctl.io/v1alpha5
kind: ClusterConfig

metadata:
  name: my-cluster
  region: ap-northeast-2

nodeGroups:
  - name: ng-1
    instanceType: t3.small
    desiredCapacity: 1
    volumeSize: 20
```

- 내가 쓰는 툴의 버전 업과 변경 사항을 알려주는 ai 알림
  - my_space의 항목들을 모니터링 하면 되겠네
  - terraform
  - eks
  - nodejs
  - kubernetes
  - grafana / loki / prometheus
- 서비스 초창기에는 ECS를 쓰다가 사이즈가 커지면 EKS로 옮기면 안되나? EKS가 해주는게 뭐지
  - kubernetes 설정
  - 내 환경은 kubernetes여야 다루는 걸 익힐 수 있다
- EKS 버전 업 시 테스트 전략 1. 테라폼으로 테스트 클러스터 생성 2. 현재 워크로드 복제 - `kubectl get all --namespace={app} -o yaml > backup.yaml` - `kubectl apply -f backup.yaml --namespace {app}` 3. 테스트 자동화 실행 - k6나 curl healthcheck, e2e 테스트 4. 업그레이드 시뮬레이션 - eksctl upgrade cluster 5. addon 호환성 확인 - vpc-cni - coredns - kube-proxy - ebs-csi - kubectl plugin 중에 convert라는게 있는데 버전 업그레이드 시 manifest를 변경해주는 커맨드 - kubescape라는 클러스터 검사 프로그램도 있음
  kubectl
  X
  kube-apiserver
  X
  controller-manager, kube-scheduler
  X-1
  kubelet, kube-proxy

#### docker compose 대신 minikube를 개발환경으로 쓰면서 연습?

그러면 docker는 아는데 kubernetes를 모르는 개발자들은 접근이 힘들다.

- 데브시스터즈에서는 관리페이지를 만들어서 클릭으로 쉽게 접근 가능하게 했다.
  - https://www.slideshare.net/seungyongoh3/ndc17-kubernetes
  - 근데 과제를 받아서 이걸 바로 실행할 수 있게 제출하려면 도커 컴포즈가
    간단하다. 컴포즈를 써야하는 경우와 아닌 경우를 어떻게 구분할까
- 카카오에서도 관리페이지에서 요청해서 중앙 자원을 사용하는 식으로 개발 인프라를 구성
- 개발 시에도 AWS 자원을 써야하니까 중앙 요청식이 관리에도 수월하지 않을까

오픈소스로 공유할 때 이미지만 만들어놓고 yaml 설정파일만 있으면 쿠버네티스를
안쓰는 사람이 쉽게 접근할 수 있을까?

- 쿠버네티스를 쓰더라도 Dockerfile은 필요하니까 compose를 굳이 제공하지 않아도
  괜찮을까
- 내가 compose 명령어 쓰는게 편해서 쓰려는거지 모두에게 편하지는 않을 수도 있다.

이게 DevOps에서 오히려 멀어지는 길이 아닐까

- Kubernetes를 익혀야하나 말아야하나가 큰 경계선일 것 같다. kubernetes는 도구일 뿐인데...
- spinnaker를 쓰면 개발과 운영의 환경을 모두 관리할 수 있을까
- 회사에서 구축한 것을 이용하는 느낌보다는 집에서 혼자 구축해도 똑같은 환경을
  만드는 것이 의미가 있겠다.
- db, kafka가 필요할 때 쉽게 추가하는 환경이 필요한거지 kubernetes가 필요한건
  아니다.
- 웹화면에서 이미지를 클릭해서 주소를 얻으면 끝. 추가 설정을 넣을 수 있어야 한다.

근데 kubernetes는 그 세세한 부분을 설정할 수 있어서 사용되는데, 웹화면에서는
간단한 것만 요청하게 된다. 그걸로 충분할까?

자꾸 운영과 개발을 분리해 생각하려고 하면 안되고 DevOps 직무의 역할은 개발자가
운영을 쉽게하는 환경 그 자체를 만드는 것일 것 같다.

- 전체적인 환경을 개선하는 것에 신경을 쓰는거지, 전체 환경을 구축해서 그 안에서
  활동하게 하도록 하는게 아니다. 미묘하다.

github action은 github에 종속적이다. CI/CD도 범용적일 필요가 있다.
코드로 파이프라인을 구성할 수 있는 점은 좋지만 스크립트를 쓰는게 더 범용적일
것이다. 근데 그럼에도 각 서비스마다 제공하는 기능을 활용해야 할 때도 있다.

- docker는 의존적이지만 추상화할 생각을 안해봤다. 무슨 차이일까. 결과물은
  image라는 범용적이고 공통적인 것이라서? 그렇다면 CI도 빌드 결과물은 같다.
- git, docker는 되고 jenkins, kubernetes는 안되나
- terraform을 선택하면서 ansible, chef와 비교했는데 왜 terraform 이 선택됐나

#### 미니큐브 개발환경 셋업

원래 docker compose에서 디폴트로 스니펫 만들어서 쓰던걸 변환하는 작업부터
시작해서 볼륨 붙이고 내부 접속, 외부 접속하는 것까지 확인

운영 환경과 미니큐브를 유동적으로 사용할 수 있는지 확인

도커 이미지는 어차피 만들어야 하는데, yaml에서 끝내면 더 좋겠다


## 모니터링 셋업
- [x] GA4 커넥션 안정적으로 등록하기 ✅ 2026-05-24
- [x] 기본 모니터링 지표 다 수집되는지 확인 ✅ 2026-06-29