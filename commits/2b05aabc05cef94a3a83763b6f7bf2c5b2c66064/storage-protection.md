# S3の用途と保護条件

添付はAPIで要求ごとに認可します。取消が確定した後の新規取得は拒否します。

## Documents7E5B2978

```json
{
  "BucketEncryption": {
    "ServerSideEncryptionConfiguration": [
      {
        "ServerSideEncryptionByDefault": {
          "SSEAlgorithm": "AES256"
        }
      }
    ]
  },
  "PublicAccessBlockConfiguration": {
    "BlockPublicAcls": true,
    "BlockPublicPolicy": true,
    "IgnorePublicAcls": true,
    "RestrictPublicBuckets": true
  },
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    },
    {
      "Key": "FumitsugiPurpose",
      "Value": "revisions"
    }
  ]
}
```

## DocumentsPolicy2E972B69

```json
{
  "Bucket": {
    "Ref": "Documents7E5B2978"
  },
  "PolicyDocument": {
    "Statement": [
      {
        "Action": "s3:*",
        "Condition": {
          "Bool": {
            "aws:SecureTransport": "false"
          }
        },
        "Effect": "Deny",
        "Principal": {
          "AWS": "*"
        },
        "Resource": [
          {
            "Fn::GetAtt": [
              "Documents7E5B2978",
              "Arn"
            ]
          },
          {
            "Fn::Join": [
              "",
              [
                {
                  "Fn::GetAtt": [
                    "Documents7E5B2978",
                    "Arn"
                  ]
                },
                "/*"
              ]
            ]
          }
        ]
      }
    ],
    "Version": "2012-10-17"
  }
}
```

## Evidence4CC26D68

```json
{
  "BucketEncryption": {
    "ServerSideEncryptionConfiguration": [
      {
        "ServerSideEncryptionByDefault": {
          "SSEAlgorithm": "AES256"
        }
      }
    ]
  },
  "PublicAccessBlockConfiguration": {
    "BlockPublicAcls": true,
    "BlockPublicPolicy": true,
    "IgnorePublicAcls": true,
    "RestrictPublicBuckets": true
  },
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    },
    {
      "Key": "FumitsugiPurpose",
      "Value": "verification"
    }
  ]
}
```

## EvidencePolicy94E40009

```json
{
  "Bucket": {
    "Ref": "Evidence4CC26D68"
  },
  "PolicyDocument": {
    "Statement": [
      {
        "Action": "s3:*",
        "Condition": {
          "Bool": {
            "aws:SecureTransport": "false"
          }
        },
        "Effect": "Deny",
        "Principal": {
          "AWS": "*"
        },
        "Resource": [
          {
            "Fn::GetAtt": [
              "Evidence4CC26D68",
              "Arn"
            ]
          },
          {
            "Fn::Join": [
              "",
              [
                {
                  "Fn::GetAtt": [
                    "Evidence4CC26D68",
                    "Arn"
                  ]
                },
                "/*"
              ]
            ]
          }
        ]
      },
      {
        "Action": [
          "s3:GetObject",
          "s3:PutObject"
        ],
        "Effect": "Allow",
        "Principal": {
          "AWS": {
            "Ref": "E2EInvoker"
          }
        },
        "Resource": {
          "Fn::Join": [
            "",
            [
              {
                "Fn::GetAtt": [
                  "Evidence4CC26D68",
                  "Arn"
                ]
              },
              "/commits/*/production.json"
            ]
          ]
        }
      }
    ],
    "Version": "2012-10-17"
  }
}
```

## SiteE53D7754

```json
{
  "BucketEncryption": {
    "ServerSideEncryptionConfiguration": [
      {
        "ServerSideEncryptionByDefault": {
          "SSEAlgorithm": "AES256"
        }
      }
    ]
  },
  "PublicAccessBlockConfiguration": {
    "BlockPublicAcls": true,
    "BlockPublicPolicy": true,
    "IgnorePublicAcls": true,
    "RestrictPublicBuckets": true
  },
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    },
    {
      "Key": "aws-cdk:cr-owned:b5f5b556",
      "Value": "true"
    },
    {
      "Key": "FumitsugiPurpose",
      "Value": "portal"
    }
  ]
}
```

## SitePolicyC4000D7D

```json
{
  "Bucket": {
    "Ref": "SiteE53D7754"
  },
  "PolicyDocument": {
    "Statement": [
      {
        "Action": "s3:*",
        "Condition": {
          "Bool": {
            "aws:SecureTransport": "false"
          }
        },
        "Effect": "Deny",
        "Principal": {
          "AWS": "*"
        },
        "Resource": [
          {
            "Fn::GetAtt": [
              "SiteE53D7754",
              "Arn"
            ]
          },
          {
            "Fn::Join": [
              "",
              [
                {
                  "Fn::GetAtt": [
                    "SiteE53D7754",
                    "Arn"
                  ]
                },
                "/*"
              ]
            ]
          }
        ]
      },
      {
        "Action": "s3:GetObject",
        "Condition": {
          "StringEquals": {
            "AWS:SourceArn": {
              "Fn::Join": [
                "",
                [
                  "arn:",
                  {
                    "Ref": "AWS::Partition"
                  },
                  ":cloudfront::",
                  {
                    "Ref": "AWS::AccountId"
                  },
                  ":distribution/",
                  {
                    "Ref": "PortalDF61C365"
                  }
                ]
              ]
            }
          }
        },
        "Effect": "Allow",
        "Principal": {
          "Service": "cloudfront.amazonaws.com"
        },
        "Resource": {
          "Fn::Join": [
            "",
            [
              {
                "Fn::GetAtt": [
                  "SiteE53D7754",
                  "Arn"
                ]
              },
              "/*"
            ]
          ]
        }
      }
    ],
    "Version": "2012-10-17"
  }
}
```

